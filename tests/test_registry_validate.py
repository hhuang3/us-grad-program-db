"""docs/spec/06_source_registry.md §5: registry validation."""

import copy
import os
import shutil
import subprocess

import pandas as pd
import pytest

from gradprog.registry.tables import load_registry
from gradprog.registry.validate import load_head_tables, validate
from helpers import REGISTRY_FIXTURES, REGISTRY_TABLES


def run(registry, candidates, **kw):
    return validate(registry, candidates, **kw)


def set_cell(df, key_col, key, col, value):
    df.loc[df[key_col] == key, col] = value


def assert_error(result, *needles):
    hits = [e for e in result.errors if all(n in e for n in needles)]
    assert hits, f"no error containing {needles}; errors were: {result.errors}"


# --- the hand-made fixture is valid --------------------------------------------

def test_fixture_has_no_errors(registry, registry_candidates):
    r = run(registry, registry_candidates)
    assert r.errors == []


def test_fixture_warns_about_proposed_page(registry, registry_candidates):
    r = run(registry, registry_candidates)
    assert any("alpha-ms-businessanalytics" in w and "pg-0004" in w for w in r.warnings)


# --- structure: columns, keys, foreign keys (§5.1) -----------------------------

def test_wrong_column_order(registry, registry_candidates):
    cols = list(registry.domains.columns)
    registry.domains = registry.domains[[cols[1], cols[0], *cols[2:]]]
    assert_error(run(registry, registry_candidates), "domains")


@pytest.mark.parametrize(
    "table, key_col, key",
    [("programs", "program_id", "alpha-ms-datascience"), ("pages", "page_id", "pg-0001"),
     ("domains", "domain", "grad.alpha.edu")],
)
def test_duplicate_primary_key(registry, registry_candidates, table, key_col, key):
    df = getattr(registry, table)
    setattr(registry, table, pd.concat([df, df[df[key_col] == key]], ignore_index=True))
    assert_error(run(registry, registry_candidates), key)


def test_duplicate_url(registry, registry_candidates):
    set_cell(registry.pages, "page_id", "pg-0005", "url", "https://grad.alpha.edu/admissions/international")
    assert_error(run(registry, registry_candidates), "https://grad.alpha.edu/admissions/international")


def test_duplicate_program_page_link(registry, registry_candidates):
    pp = registry.program_pages
    registry.program_pages = pd.concat([pp, pp.iloc[[0]]], ignore_index=True)
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "pg-0001")


def test_duplicate_link_ignores_scope_note(registry, registry_candidates):
    pp = registry.program_pages
    dup = pp.iloc[[0]].copy()
    dup["scope_note"] = "different note"
    registry.program_pages = pd.concat([pp, dup], ignore_index=True)
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "pg-0001")


def test_scope_note_must_be_single_line(registry, registry_candidates):
    registry.program_pages.loc[0, "scope_note"] = "line one\nline two"
    assert_error(run(registry, registry_candidates), "scope_note", "pg-0001")


def test_unitid_cip_not_in_candidates(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "gamma-ms-statistics", "cip_code", "27.0599")
    assert_error(run(registry, registry_candidates), "gamma-ms-statistics")


@pytest.mark.parametrize("col, value", [("cip_group", "ds"), ("institution_name", "Gamma Inst.")])
def test_program_must_match_candidate_row(registry, registry_candidates, col, value):
    set_cell(registry.programs, "program_id", "gamma-ms-statistics", col, value)
    assert_error(run(registry, registry_candidates), "gamma-ms-statistics", col)


def test_page_domain_must_exist(registry, registry_candidates):
    registry.domains = registry.domains[registry.domains["domain"] != "business.alpha.edu"]
    assert_error(run(registry, registry_candidates), "business.alpha.edu")


@pytest.mark.parametrize("col, value", [("program_id", "nobody-ms-x"), ("page_id", "pg-0999")])
def test_program_pages_both_ends_exist(registry, registry_candidates, col, value):
    registry.program_pages.loc[0, col] = value
    assert_error(run(registry, registry_candidates), value)


# --- enums, dates, status combinations ----------------------------------------

@pytest.mark.parametrize(
    "table, key_col, key, col, value",
    [
        ("programs", "program_id", "gamma-ms-statistics", "delivery_mode", "remote"),
        ("programs", "program_id", "gamma-ms-statistics", "status", "maybe"),
        ("programs", "program_id", "gamma-ms-statistics", "degree_type", "phd"),
        ("programs", "program_id", "gamma-ms-statistics", "batch", "pilot2"),
        ("programs", "program_id", "gamma-ms-statistics", "added_at", "2026/10/01"),
        ("pages", "page_id", "pg-0001", "page_type", "homepage"),
        ("pages", "page_id", "pg-0001", "owner_level", "school"),
        ("pages", "page_id", "pg-0001", "url_status", "ok"),
        ("pages", "page_id", "pg-0001", "content_format", "docx"),
        ("pages", "page_id", "pg-0001", "robots_allowed", "partial"),
        ("pages", "page_id", "pg-0001", "crawl_allowed", "yes"),
        ("pages", "page_id", "pg-0001", "added_at", "yesterday"),
        ("domains", "domain", "grad.alpha.edu", "robots_status", "ok"),
        ("domains", "domain", "grad.alpha.edu", "robots_allows_registered_paths", "some"),
        ("domains", "domain", "grad.alpha.edu", "tos_status", "fine"),
        ("domains", "domain", "grad.alpha.edu", "robots_checked_at", "2026-10-01 12:00"),
    ],
)
def test_invalid_values(registry, registry_candidates, table, key_col, key, col, value):
    set_cell(getattr(registry, table), key_col, key, col, value)
    assert_error(run(registry, registry_candidates), key, col)


def test_no_pages_summary_is_valid(registry, registry_candidates):
    set_cell(registry.domains, "domain", "grad.alpha.edu", "robots_allows_registered_paths", "no_pages")
    assert run(registry, registry_candidates).errors == []


def test_unchecked_domain_columns_may_be_empty(registry, registry_candidates):
    for col in ["robots_checked_at", "robots_status", "robots_allows_registered_paths"]:
        set_cell(registry.domains, "domain", "grad.alpha.edu", col, "")
    assert run(registry, registry_candidates).errors == []


@pytest.mark.parametrize(
    "program_id, col, value",
    [
        ("delta-other-mbaanalytics", "exclusion_reason", ""),          # excluded needs a reason
        ("alpha-ms-datascience", "exclusion_reason", "mba"),           # selected must not have a reason
        ("gamma-ms-statistics", "exclusion_reason", "duplicate"),      # backlog must not have a reason
        ("delta-other-mbaanalytics", "exclusion_reason", "too_expensive"),
        ("alpha-ms-datascience", "selection_note", ""),                # selected needs a note
        ("delta-other-mbaanalytics", "selection_note", ""),            # excluded needs a note
    ],
)
def test_status_combinations(registry, registry_candidates, program_id, col, value):
    set_cell(registry.programs, "program_id", program_id, col, value)
    assert_error(run(registry, registry_candidates), program_id)


def test_not_admitting_is_a_valid_exclusion_reason(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "delta-other-mbaanalytics", "exclusion_reason", "not_admitting")
    assert run(registry, registry_candidates).errors == []


def test_backlog_without_note_is_fine(registry, registry_candidates):
    assert registry.programs.set_index("program_id").loc["gamma-ms-statistics", "selection_note"] == ""
    assert run(registry, registry_candidates).errors == []


# --- program_id format and placeholder rows (§2.1, §3.1) ----------------------

@pytest.mark.parametrize("bad", ["Alpha-MS-DataScience", "alpha-ms", "alpha_ms_ds", "alpha-ma-datascience", "alpha--ms-ds"])
def test_program_id_format(registry, registry_candidates, bad):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "program_id", bad)
    registry.program_pages.loc[registry.program_pages["program_id"] == "alpha-ms-datascience", "program_id"] = bad
    assert_error(run(registry, registry_candidates), bad)


def test_placeholder_id_must_use_none_segment(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "epsilon-none-307099", "program_id", "epsilon-ms-307099")
    assert_error(run(registry, registry_candidates), "epsilon-ms-307099")


@pytest.mark.parametrize("col", ["program_name", "degree_type"])
def test_non_placeholder_rows_need_name_and_degree(registry, registry_candidates, col):
    set_cell(registry.programs, "program_id", "delta-other-mbaanalytics", col, "")
    assert_error(run(registry, registry_candidates), "delta-other-mbaanalytics")


# --- URLs and derived columns -------------------------------------------------

@pytest.mark.parametrize(
    "url",
    ["http://datascience.alpha.edu/ms", "https://datascience.alpha.edu/ms#top",
     "https://DataScience.alpha.edu/ms", "https://datascience.alpha.edu/ms?utm_source=x"],
)
def test_url_must_be_https_and_normalized(registry, registry_candidates, url):
    set_cell(registry.pages, "page_id", "pg-0001", "url", url)
    assert_error(run(registry, registry_candidates), "pg-0001")


def test_domain_must_match_url(registry, registry_candidates):
    set_cell(registry.pages, "page_id", "pg-0001", "domain", "grad.alpha.edu")
    assert_error(run(registry, registry_candidates), "pg-0001", "domain")


@pytest.mark.parametrize("bad", ["page-1", "pg-1", "pg-00a1", "PG-0001"])
def test_page_id_format(registry, registry_candidates, bad):
    set_cell(registry.pages, "page_id", "pg-0001", "page_id", bad)
    registry.program_pages.loc[registry.program_pages["page_id"] == "pg-0001", "page_id"] = bad
    assert_error(run(registry, registry_candidates), bad)


def test_stale_crawl_allowed(registry, registry_candidates):
    set_cell(registry.domains, "domain", "business.alpha.edu", "tos_status", "no_restriction")
    r = run(registry, registry_candidates)
    assert_error(r, "pg-0003", "crawl_allowed")
    assert any("derive" in e for e in r.errors)


# --- selected programs (§5.2) -------------------------------------------------

def test_selected_online_is_error(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "delivery_mode", "online")
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "online")


def test_selected_unknown_delivery_warns_by_default_errors_when_ready(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "delivery_mode", "unknown")
    r = run(registry, registry_candidates)
    assert not any("alpha-ms-datascience" in e for e in r.errors)
    assert any("alpha-ms-datascience" in w and "unknown" in w for w in r.warnings)
    assert_error(run(registry, registry_candidates, ready=True, batch="pilot"), "alpha-ms-datascience", "unknown")


@pytest.mark.parametrize(
    "name",
    ["Analytics MBA", "STEM mba in Business Analytics", "M.B.A. in Analytics", "M.B.A Analytics",
     "Master of Business Administration (Analytics)"],
)
def test_mba_is_a_warning(registry, registry_candidates, name):
    set_cell(registry.programs, "program_id", "alpha-ms-businessanalytics", "program_name", name)
    r = run(registry, registry_candidates)
    assert not any("alpha-ms-businessanalytics" in e for e in r.errors)
    assert any("alpha-ms-businessanalytics" in w and "MBA" in w for w in r.warnings)


@pytest.mark.parametrize("name", ["MS in Ambassador Analytics", "Master of Business Analytics", "MSBA"])
def test_mba_check_avoids_false_positives(registry, registry_candidates, name):
    set_cell(registry.programs, "program_id", "alpha-ms-businessanalytics", "program_name", name)
    r = run(registry, registry_candidates)
    assert not any("MBA" in w and "alpha-ms-businessanalytics" in w for w in r.warnings)


def test_selected_needs_program_home(registry, registry_candidates):
    registry.program_pages = registry.program_pages[
        ~((registry.program_pages["program_id"] == "alpha-ms-datascience")
          & (registry.program_pages["page_id"] == "pg-0001"))]
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "program_home")


def test_selected_needs_admissions_or_requirements(registry, registry_candidates):
    registry.program_pages = registry.program_pages[
        ~((registry.program_pages["program_id"] == "alpha-ms-datascience")
          & (registry.program_pages["page_id"] == "pg-0002"))]
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "admissions")


def test_requirements_page_satisfies_rule(registry, registry_candidates):
    # alpha-ms-businessanalytics has a requirements page (pg-0004) as well as the shared admissions page
    registry.program_pages = registry.program_pages[
        ~((registry.program_pages["program_id"] == "alpha-ms-businessanalytics")
          & (registry.program_pages["page_id"] == "pg-0002"))]
    assert run(registry, registry_candidates).errors == []


def test_excluded_and_backlog_need_no_pages(registry, registry_candidates):
    r = run(registry, registry_candidates)
    assert not any(p in e for e in r.errors for p in ["delta-other-mbaanalytics", "epsilon-none-307099",
                                                      "gamma-ms-statistics"])


# --- --ready --batch pilot (§5.2) ---------------------------------------------

def test_ready_pilot_errors(registry, registry_candidates):
    r = run(registry, registry_candidates, ready=True, batch="pilot")
    assert_error(r, "alpha-ms-businessanalytics", "pg-0004")          # proposed page
    assert_error(r, "alpha-ms-businessanalytics", "pg-0003", "program_home")  # program_home not crawlable
    assert not any("alpha-ms-datascience" in e for e in r.errors)


def test_ready_pilot_reports_blocked_pages_with_reasons(registry, registry_candidates):
    r = run(registry, registry_candidates, ready=True, batch="pilot")
    blocked = {(b["page_id"], b["domain"], b["reason"]) for b in r.report["ready_crawl_blocked"]}
    assert blocked == {
        ("pg-0003", "business.alpha.edu", "tos"),
        ("pg-0004", "business.alpha.edu", "robots_disallowed"),
        ("pg-0005", "grad.alpha.edu", "not_checked"),
    }


# --- crawl reasons, site blocking and fetch_method (06 §5.2, 2026-10-03) -------

def url_check(*rows):
    return pd.DataFrame([{"page_id": p, "url": "", "result": r, "http_status": c, "final_url": "",
                          "checked_at": "2026-10-03T00:00:00Z"} for p, r, c in rows])


def test_robots_unavailable_is_its_own_reason(registry, registry_candidates):
    set_cell(registry.domains, "domain", "datascience.alpha.edu", "robots_status", "error")
    set_cell(registry.pages, "page_id", "pg-0001", "robots_allowed", "no")
    set_cell(registry.pages, "page_id", "pg-0001", "crawl_allowed", "false")
    r = run(registry, registry_candidates, ready=True, batch="pilot")
    reasons = {b["page_id"]: b["reason"] for b in r.report["ready_crawl_blocked"]}
    assert reasons["pg-0001"] == "robots_unavailable"
    assert reasons["pg-0004"] == "robots_disallowed"
    assert_error(r, "alpha-ms-datascience", "pg-0001", "robots_unavailable")


def test_site_blocked_403_makes_page_not_crawlable(registry, registry_candidates):
    checks = url_check(("pg-0001", "error", "403"), ("pg-0002", "ok", "200"))
    r = run(registry, registry_candidates, ready=True, batch="pilot", url_check=checks)
    reasons = {b["page_id"]: b["reason"] for b in r.report["ready_crawl_blocked"]}
    assert reasons["pg-0001"] == "site_blocked_403"
    assert "pg-0002" not in reasons
    assert_error(r, "alpha-ms-datascience", "pg-0001", "site_blocked_403")


def test_javascript_challenge_makes_page_not_crawlable(registry, registry_candidates):
    # 06 §5.2 (2026-11-22): a 202 whose final URL carries a challenge parameter counts as blocked, like a 403.
    checks = url_check(("pg-0001", "redirected", "202"), ("pg-0002", "redirected", "202"))
    checks.loc[0, "final_url"] = "https://datascience.alpha.edu/ms?challenge=d06e90d7"
    checks.loc[1, "final_url"] = "https://datascience.alpha.edu/ms/new"
    r = run(registry, registry_candidates, ready=True, batch="pilot", url_check=checks)
    reasons = {b["page_id"]: b["reason"] for b in r.report["ready_crawl_blocked"]}
    assert reasons["pg-0001"] == "site_challenge"
    assert "pg-0002" not in reasons


def test_other_check_errors_are_not_site_blocking(registry, registry_candidates):
    checks = url_check(("pg-0001", "error", "500"), ("pg-0002", "broken", "404"))
    r = run(registry, registry_candidates, ready=True, batch="pilot", url_check=checks)
    assert not any(b["page_id"] in ("pg-0001", "pg-0002") for b in r.report["ready_crawl_blocked"])


def test_without_url_check_site_blocking_is_unknown(registry, registry_candidates):
    r = run(registry, registry_candidates, ready=True, batch="pilot", url_check=None)
    assert any("url_check" in w for w in r.warnings)


def test_fetch_method_rules(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "fetch_method", "")
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "fetch_method")


@pytest.mark.parametrize("program_id, value", [("alpha-ms-datascience", "crawler"),
                                                ("gamma-ms-statistics", "auto")])
def test_fetch_method_invalid_or_on_unselected(registry, registry_candidates, program_id, value):
    set_cell(registry.programs, "program_id", program_id, "fetch_method", value)
    assert_error(run(registry, registry_candidates), program_id, "fetch_method")


def test_manual_program_does_not_need_crawlable_home(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-businessanalytics", "fetch_method", "manual")
    set_cell(registry.pages, "page_id", "pg-0004", "url_status", "confirmed")
    r = run(registry, registry_candidates, ready=True, batch="pilot")
    assert not any("alpha-ms-businessanalytics" in e for e in r.errors)
    assert r.report["ready_manual_programs"] == ["alpha-ms-businessanalytics"]


def test_manual_program_still_needs_confirmed_pages(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-businessanalytics", "fetch_method", "manual")
    assert_error(run(registry, registry_candidates, ready=True, batch="pilot"), "alpha-ms-businessanalytics", "pg-0004")


def test_ready_only_checks_requested_batch(registry, registry_candidates):
    r = run(registry, registry_candidates, ready=True, batch="main")
    assert r.errors == []


# --- reports (§5.3) -----------------------------------------------------------

def test_quota_report(registry, registry_candidates):
    q = run(registry, registry_candidates).report["quota"]
    assert q["ds"] == {"target": 25, "selected": 1, "pilot": 1, "main": 0, "expansion": 0, "popular": 0}
    assert q["analytics"]["selected"] == 1
    assert q["stats"]["selected"] == 0 and q["mgmt_sci"]["target"] == 20 and q["econ"]["target"] == 10
    # 06 §2.3 expansion quotas (2026-11-22), 57 in all.
    targets = {g: q[g]["target"] for g in ("cs", "ece", "fin_eng", "ieor", "info_sys", "biostat")}
    assert targets == {"cs": 15, "ece": 10, "fin_eng": 10, "ieor": 8, "info_sys": 8, "biostat": 6}


def test_status_and_reason_counts(registry, registry_candidates):
    rep = run(registry, registry_candidates).report
    assert rep["status_counts"]["ds"] == {"selected": 1, "excluded": 1, "backlog": 0}
    assert rep["status_counts"]["stats"] == {"selected": 0, "excluded": 0, "backlog": 1}
    assert rep["exclusion_reasons"] == {"mba": 1, "not_found": 1}


def test_crawl_and_sharing_report(registry, registry_candidates):
    rep = run(registry, registry_candidates).report
    assert {(b["page_id"], b["reason"]) for b in rep["crawl_blocked_pages"]} == {
        ("pg-0003", "tos"), ("pg-0004", "robots_disallowed"), ("pg-0005", "not_checked")}
    assert rep["tos_not_ok_domains"] == ["business.alpha.edu"]
    assert rep["shared_pages"] == 1
    assert rep["graduate_school_pages"] == 2


# --- no deletion vs. git HEAD (§5.1) ------------------------------------------

def test_first_commit_previous_none_passes(registry, registry_candidates):
    assert run(registry, registry_candidates, previous=None).errors == []


def test_first_commit_previous_tables_missing_passes(registry, registry_candidates):
    previous = {name: None for name in ["programs", "pages", "program_pages", "domains"]}
    assert run(registry, registry_candidates, previous=previous).errors == []


def previous_from(registry):
    return {"programs": registry.programs.copy(), "pages": registry.pages.copy(),
            "program_pages": registry.program_pages.copy(), "domains": registry.domains.copy()}


def test_unchanged_previous_passes(registry, registry_candidates):
    assert run(registry, registry_candidates, previous=previous_from(registry)).errors == []


@pytest.mark.parametrize(
    "table, key_col, key",
    [("programs", "program_id", "gamma-ms-statistics"), ("domains", "domain", "grad.alpha.edu"),
     ("pages", "page_id", "pg-0005")],
)
def test_deleted_rows_are_errors(registry, registry_candidates, table, key_col, key):
    previous = previous_from(registry)
    df = getattr(registry, table)
    setattr(registry, table, df[df[key_col] != key])
    if table == "pages":
        registry.program_pages = registry.program_pages[registry.program_pages["page_id"] != key]
    assert_error(run(registry, registry_candidates, previous=previous), key)


def test_changed_page_added_at_is_error(registry, registry_candidates):
    previous = previous_from(registry)
    set_cell(registry.pages, "page_id", "pg-0001", "added_at", "2026-10-05")
    assert_error(run(registry, registry_candidates, previous=previous), "pg-0001", "added_at")


def test_url_change_keeps_page_id_and_is_allowed(registry, registry_candidates):
    previous = previous_from(registry)
    set_cell(registry.pages, "page_id", "pg-0001", "url", "https://datascience.alpha.edu/ms/")
    assert run(registry, registry_candidates, previous=previous).errors == []


def git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True,
                   env={**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
                        "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com",
                        "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"})


def test_load_head_tables_first_commit(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    (repo / "README.md").write_text("x\n")
    git(repo, "add", "README.md")
    git(repo, "commit", "-q", "-m", "init")
    reg = repo / "data" / "registry"
    shutil.copytree(REGISTRY_FIXTURES, reg)      # present on disk but not committed
    tables = load_head_tables(repo)
    assert tables == {"programs": None, "pages": None, "program_pages": None, "domains": None}


def test_load_head_tables_after_commit(tmp_path):
    repo = tmp_path / "repo"
    reg = repo / "data" / "registry"
    reg.mkdir(parents=True)
    for name in REGISTRY_TABLES:
        shutil.copy(REGISTRY_FIXTURES / name, reg / name)
    git(repo, "init", "-q")
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "registry")
    (reg / "programs.csv").write_text("changed on disk\n")
    tables = load_head_tables(repo)
    assert list(tables["programs"]["program_id"])[:1] == ["alpha-ms-datascience"]   # HEAD content, not disk
    assert tables["programs"]["exclusion_reason"].iloc[0] == ""


def test_load_head_tables_outside_git(tmp_path):
    assert load_head_tables(tmp_path) is None


def test_validate_does_not_modify_tables(registry, registry_candidates):
    before = copy.deepcopy([registry.programs, registry.pages, registry.program_pages, registry.domains])
    run(registry, registry_candidates, ready=True, batch="pilot")
    after = [registry.programs, registry.pages, registry.program_pages, registry.domains]
    for a, b in zip(before, after):
        assert a.equals(b)


# --- retired pages (§3.2, §5.1, §5.2, §5.3) ------------------------------------

def retire(registry, page_id, note="retired 2026-10-06: requires login"):
    set_cell(registry.pages, "page_id", page_id, "url_status", "retired")
    set_cell(registry.program_pages, "page_id", page_id, "scope_note", note)


def test_retired_page_is_not_checked_as_unconfirmed(registry, registry_candidates):
    retire(registry, "pg-0004")
    set_cell(registry.pages, "page_id", "pg-0003", "url_status", "confirmed")
    r = run(registry, registry_candidates)
    assert r.errors == [] and not any("pg-0004" in w for w in r.warnings)


@pytest.mark.parametrize("note", ["", "no longer public", "retired: login", "retired 2026-13-01: login"])
def test_retired_page_needs_dated_reason(registry, registry_candidates, note):
    retire(registry, "pg-0004", note)
    assert_error(run(registry, registry_candidates), "pg-0004", "retired")


def test_retired_reason_needed_on_every_link(registry, registry_candidates):
    retire(registry, "pg-0002")
    set_cell(registry.program_pages, "program_id", "alpha-ms-datascience", "scope_note", "")
    assert_error(run(registry, registry_candidates), "pg-0002", "retired")


def test_retired_program_home_needs_replacement(registry, registry_candidates):
    retire(registry, "pg-0001")
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "program_home")


def test_retired_page_not_in_blocked_lists(registry, registry_candidates):
    retire(registry, "pg-0005")
    r = run(registry, registry_candidates, ready=True, batch="pilot")
    assert "pg-0005" not in {b["page_id"] for b in r.report["ready_crawl_blocked"]}
    assert "pg-0005" not in {b["page_id"] for b in r.report["crawl_blocked_pages"]}


# --- intake_terms (§3.1, §5.2; 2026-10-12) -------------------------------------

@pytest.mark.parametrize("ready", [False, True])
def test_intake_terms_required_for_selected(registry, registry_candidates, ready):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "intake_terms", "")
    assert_error(run(registry, registry_candidates, ready=ready, batch="pilot"), "alpha-ms-datascience", "intake_terms")


@pytest.mark.parametrize("value", ["winter", "Fall", "spring;fall", "fall;fall", "fall,spring", "fall; spring", ";fall"])
def test_intake_terms_invalid_values(registry, registry_candidates, value):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "intake_terms", value)
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "intake_terms")


@pytest.mark.parametrize("value", ["fall", "spring", "fall;spring;summer", "spring;summer"])
def test_intake_terms_valid_values(registry, registry_candidates, value):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "intake_terms", value)
    assert not any("intake_terms" in e for e in run(registry, registry_candidates).errors)


@pytest.mark.parametrize("value", ["", "fall"])
def test_intake_terms_optional_when_not_selected(registry, registry_candidates, value):
    set_cell(registry.programs, "program_id", "gamma-ms-statistics", "intake_terms", value)
    assert not any("intake_terms" in e for e in run(registry, registry_candidates).errors)


def test_intake_terms_checked_when_not_selected(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "gamma-ms-statistics", "intake_terms", "winter")
    assert_error(run(registry, registry_candidates), "gamma-ms-statistics", "intake_terms")


# --- display names (06 §3.1, 2026-11-20) ---------------------------------------

def test_selected_programs_need_a_short_name(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "institution_short", "")
    set_cell(registry.programs, "program_id", "alpha-ms-businessanalytics", "institution_short", "")
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "institution_short is required")


def test_other_degrees_need_an_abbreviation_from_the_name_or_a_label(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "program_id", "alpha-other-datascience")
    set_cell(registry.programs, "program_id", "alpha-other-datascience", "degree_type", "other")
    set_cell(registry.programs, "program_id", "alpha-other-datascience", "program_name", "Master of Data Things")
    assert_error(run(registry, registry_candidates), "alpha-other-datascience", "no degree abbreviation")
    set_cell(registry.programs, "program_id", "alpha-other-datascience", "program_name", "Master of Data Things (MDT)")
    assert not [e for e in run(registry, registry_candidates).errors if "degree" in e]


def test_display_names_must_agree_within_an_institution(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "institution_short", "Alpha")
    set_cell(registry.programs, "program_id", "alpha-ms-businessanalytics", "institution_short", "AU")
    assert_error(run(registry, registry_candidates), "alpha-ms-businessanalytics", "same institution")


def test_degree_label_is_only_for_other(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "degree_label", "MSDS")
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "degree_label")


# --- display group and CIP source (06 §2.8, §3.1, 2026-11-23) -------------------

def test_display_group_needs_a_cip_source(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "display_group", "fin_eng")
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "cip_source")
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "cip_source", "inferred")
    assert run(registry, registry_candidates).errors == []


def test_cip_source_may_be_filled_without_a_display_group(registry, registry_candidates):
    # 06 §3.1 (2026-12-05): the popular batch records the CIP basis of every program.
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "cip_source", "school_stated")
    assert run(registry, registry_candidates).errors == []


@pytest.mark.parametrize("group, source", [("finance", "inferred"), ("ds", "inferred"), ("fin_eng", "guessed")])
def test_display_group_and_cip_source_values(registry, registry_candidates, group, source):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "display_group", group)
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "cip_source", source)
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience")


def test_quota_counts_the_display_group(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "display_group", "fin_eng")
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "cip_source", "inferred")
    q = run(registry, registry_candidates).report["quota"]
    assert q["ds"]["selected"] == 0 and q["fin_eng"]["selected"] == 1


def test_manual_cadence_values(registry, registry_candidates):
    set_cell(registry.pages, "page_id", "pg-0001", "manual_cadence", "biweekly")
    assert run(registry, registry_candidates).errors == []
    set_cell(registry.pages, "page_id", "pg-0001", "manual_cadence", "weekly")
    assert_error(run(registry, registry_candidates), "pg-0001", "manual_cadence")


# --- popular batch (06 §2.9, 2026-12-05) -------------------------------------------

def test_popular_is_a_batch(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "batch", "popular")
    assert run(registry, registry_candidates).errors == []


def non_target(registry, cip="30.3001", unitid="200001", name="Alpha University"):
    """alpha-ms-datascience moved to a CIP that is not a candidate row (06 §2.9 owner exception)."""
    for col, value in (("cip_code", cip), ("cip_group", ""), ("display_group", "ds"),
                       ("cip_source", "school_stated"), ("unitid", unitid), ("institution_name", name)):
        set_cell(registry.programs, "program_id", "alpha-ms-datascience", col, value)


def test_non_target_cip_with_display_group_is_accepted(registry, registry_candidates):
    non_target(registry)
    result = run(registry, registry_candidates)
    assert result.errors == []
    assert result.report["quota"]["ds"]["selected"] == 1


def test_non_target_cip_needs_display_group_and_source(registry, registry_candidates):
    non_target(registry)
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "display_group", "")
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "cip_source", "")
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "not a row of candidates.csv")


@pytest.mark.parametrize("kw, needle", [
    ({"unitid": "999999", "name": "Nowhere College"}, "unitid"),
    ({"name": "Alpha College"}, "institution_name"),
    ({"cip": "30.30"}, "cip_code"),
])
def test_non_target_cip_still_needs_a_known_school_and_a_valid_code(registry, registry_candidates, kw, needle):
    non_target(registry, **kw)
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", needle)


def test_empty_cip_group_on_a_candidate_row_is_an_error(registry, registry_candidates):
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "cip_group", "")
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "display_group", "ds")
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "cip_source", "inferred")
    assert_error(run(registry, registry_candidates), "alpha-ms-datascience", "cip_group")


# --- fetch_override (06 §3.2, 2026-12-05) ------------------------------------------

def test_fetch_override_values(registry, registry_candidates):
    set_cell(registry.pages, "page_id", "pg-0001", "fetch_override", "manual")
    set_cell(registry.programs, "program_id", "alpha-ms-datascience", "fetch_method", "manual")
    assert run(registry, registry_candidates).errors == []
    set_cell(registry.pages, "page_id", "pg-0001", "fetch_override", "auto")
    assert_error(run(registry, registry_candidates), "pg-0001", "fetch_override")


def test_fetch_override_makes_a_page_not_crawlable(registry, registry_candidates):
    set_cell(registry.pages, "page_id", "pg-0001", "fetch_override", "manual")
    result = run(registry, registry_candidates, ready=True, batch="pilot")
    assert_error(result, "alpha-ms-datascience", "pg-0001", "manual_override")
