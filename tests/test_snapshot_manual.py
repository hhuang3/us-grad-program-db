"""docs/spec/07_snapshots.md §5.2: manual-due and register-manual (offline)."""

import hashlib
import os
from datetime import datetime, timezone

import pandas as pd
import pytest

from gradprog.snapshot.manual import manual_due, register_from_dir, register_manual, render_manual_due
from gradprog.snapshot.normalize import NORMALIZER_VERSION
from gradprog.snapshot.store import SnapshotError, SnapshotStore
from helpers import make_mhtml, make_pdf

T = {"char_drop": 0.5, "min_similarity": 0.3}
URL3 = "https://business.alpha.edu/msba"
URL4 = "https://business.alpha.edu/msba/admissions?term=fall"
BODY = "<html><body><main><h1>MS Business Analytics</h1>" + "".join(
    f"<p>Requirement {i}: details.</p>" for i in range(10)) + "</main></body></html>"


@pytest.fixture
def reg(registry):
    """alpha-ms-businessanalytics is manual: pg-0003 and pg-0004 are manual pages."""
    p = registry.programs
    p.loc[p.program_id == "alpha-ms-businessanalytics", "fetch_method"] = "manual"
    return registry


@pytest.fixture
def store(tmp_path):
    return SnapshotStore(tmp_path / "snapshots")


def write(tmp_path, name, data):
    path = tmp_path / "downloads" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def reg_one(reg, store, path, page="pg-0003", when="2026-10-06T10:00:00Z"):
    return register_manual(reg, store, page, path, retrieved_at=when, now=lambda: "2026-10-06T12:00:00Z",
                           thresholds=T, rules={})


# --- register-manual ----------------------------------------------------------

def test_register_mhtml(reg, store, tmp_path):
    src = write(tmp_path, "msba.mhtml", make_mhtml(URL3, BODY))
    row = reg_one(reg, store, src)
    assert (row["method"], row["content_type"], row["final_url"], row["classification"]) == (
        "manual", "mhtml", URL3, "first_capture")
    assert (row["requested_url"], row["http_status"], row["retrieved_at"]) == (URL3, "", "2026-10-06T10:00:00Z")
    raw = store.raw_path("pg-0003", row["snapshot_id"], "mhtml")
    assert raw.read_bytes() == src.read_bytes() and src.exists()          # copied, not moved
    assert row["raw_sha256"] == hashlib.sha256(src.read_bytes()).hexdigest()
    assert store.read_runs().iloc[-1]["method"] == "manual"


def test_second_capture_unchanged(reg, store, tmp_path):
    reg_one(reg, store, write(tmp_path, "a.mhtml", make_mhtml(URL3, BODY)))
    row = reg_one(reg, store, write(tmp_path, "b.mhtml", make_mhtml(URL3, BODY)), when="2026-10-20T10:00:00Z")
    assert row["classification"] == "unchanged"


def test_location_mismatch_is_rejected(reg, store, tmp_path):
    src = write(tmp_path, "wrong.mhtml", make_mhtml("https://business.alpha.edu/mba", BODY))
    with pytest.raises(SnapshotError, match="business.alpha.edu/mba"):
        reg_one(reg, store, src)
    assert not (store.root / "index.csv").exists()


def test_location_matches_known_redirect_target(reg, store, tmp_path):
    reg_one(reg, store, write(tmp_path, "a.mhtml", make_mhtml(URL3, BODY)))
    ix = store.read_index().iloc[0].to_dict()
    ix.update(snapshot_id="snap-20261007T000000Z-pg-0003", retrieved_at="2026-10-07T00:00:00Z",
              final_url="https://business.alpha.edu/programs/msba", method="auto", classification="unchanged")
    store.append_index(ix)
    first = store.norm_path("pg-0003", store.read_index().iloc[0]["snapshot_id"], NORMALIZER_VERSION)
    store.norm_path("pg-0003", ix["snapshot_id"], NORMALIZER_VERSION).write_bytes(first.read_bytes())   # a real row has its text
    row = reg_one(reg, store, write(tmp_path, "moved.mhtml", make_mhtml("https://business.alpha.edu/programs/msba", BODY)),
                  when="2026-10-21T00:00:00Z")
    assert row["final_url"] == "https://business.alpha.edu/programs/msba"


def test_location_is_normalized_before_comparison(reg, store, tmp_path):
    src = write(tmp_path, "q.mhtml", make_mhtml("https://Business.alpha.edu/msba/admissions?term=fall&utm_source=x#top", BODY))
    assert reg_one(reg, store, src, page="pg-0004")["classification"] == "first_capture"


def test_missing_location_is_rejected(reg, store, tmp_path):
    src = write(tmp_path, "noloc.mhtml", make_mhtml(URL3, BODY, snapshot_header=False, part_location=False))
    with pytest.raises(SnapshotError):
        reg_one(reg, store, src)


def test_register_pdf(reg, store, tmp_path):
    src = write(tmp_path, "msba.pdf", make_pdf(["MSBA requirements", "Deadline January 15"]))
    row = reg_one(reg, store, src)
    assert (row["content_type"], row["final_url"], row["classification"]) == ("pdf", URL3, "first_capture")


@pytest.mark.parametrize("name, data", [("page.html", b"<p>x</p>"), ("fake.pdf", b"<html>not a pdf</html>")])
def test_wrong_file_type_is_rejected(reg, store, tmp_path, name, data):
    with pytest.raises(SnapshotError):
        reg_one(reg, store, write(tmp_path, name, data))


def test_only_manual_pages(reg, store, tmp_path):
    src = write(tmp_path, "ds.mhtml", make_mhtml("https://datascience.alpha.edu/ms", BODY))
    with pytest.raises(SnapshotError, match="pg-0001"):
        reg_one(reg, store, src, page="pg-0001")


def test_date_only_retrieved_at(reg, store, tmp_path):
    row = reg_one(reg, store, write(tmp_path, "a.mhtml", make_mhtml(URL3, BODY)), when="2026-10-06")
    assert row["retrieved_at"] == "2026-10-06T00:00:00Z" and "time_unknown" in row["note"]


def test_retrieved_at_from_file_mtime(reg, store, tmp_path):
    src = write(tmp_path, "a.mhtml", make_mhtml(URL3, BODY))
    ts = datetime(2026, 10, 6, 13, 31, 0, tzinfo=timezone.utc).timestamp()
    os.utime(src, (ts, ts))
    row = register_manual(reg, store, "pg-0003", src, retrieved_at=None, now=lambda: "2026-10-07T00:00:00Z",
                          thresholds=T, rules={})
    assert row["retrieved_at"] == "2026-10-06T13:31:00Z" and "retrieved_at_from_mtime" in row["note"]


def test_empty_saved_page_is_fetch_error(reg, store, tmp_path):
    src = write(tmp_path, "empty.mhtml", make_mhtml(URL3, "<html><body><script>x()</script></body></html>"))
    row = reg_one(reg, store, src)
    assert row["classification"] == "fetch_error" and "可能需要 JavaScript 渲染" in row["note"]


# --- --from-dir ---------------------------------------------------------------

def test_from_dir(reg, store, tmp_path):
    write(tmp_path, "one.mhtml", make_mhtml(URL3, BODY))
    write(tmp_path, "two.mhtml", make_mhtml(URL4, BODY))
    write(tmp_path, "unknown.mhtml", make_mhtml("https://business.alpha.edu/elsewhere", BODY))
    write(tmp_path, "auto.mhtml", make_mhtml("https://datascience.alpha.edu/ms", BODY))
    write(tmp_path, "doc.pdf", make_pdf(["x"]))
    write(tmp_path, "notes.txt", b"ignore me")
    registered, unmatched = register_from_dir(reg, store, tmp_path / "downloads", retrieved_at="2026-10-06",
                                              now=lambda: "2026-10-06T12:00:00Z", thresholds=T, rules={})
    assert sorted(r["page_id"] for r in registered) == ["pg-0003", "pg-0004"]
    assert sorted(u["file"] for u in unmatched) == ["auto.mhtml", "doc.pdf", "unknown.mhtml"]
    assert len(store.read_runs()) == 1
    assert store.read_index()["run_id"].nunique() == 1


# --- manual-due ---------------------------------------------------------------

def test_never_captured_pages_are_due(reg, store):
    due = manual_due(reg, store, today="2026-10-06")
    assert list(due["page_id"]) == ["pg-0003", "pg-0004"]
    assert set(due["last_retrieved"]) == {""}


@pytest.mark.parametrize("today, due_pages", [("2026-10-19", ["pg-0004"]), ("2026-10-20", ["pg-0003", "pg-0004"])])
def test_fourteen_day_rule(reg, store, tmp_path, today, due_pages):
    reg_one(reg, store, write(tmp_path, "a.mhtml", make_mhtml(URL3, BODY)), when="2026-10-06T23:00:00Z")
    assert list(manual_due(reg, store, today=today)["page_id"]) == due_pages


def test_failed_capture_does_not_reset_the_clock(reg, store, tmp_path):
    src = write(tmp_path, "empty.mhtml", make_mhtml(URL3, "<html><body></body></html>"))
    reg_one(reg, store, src, when="2026-10-06T10:00:00Z")
    assert "pg-0003" in list(manual_due(reg, store, today="2026-10-07")["page_id"])


def test_render_manual_due(reg, store):
    md = render_manual_due(manual_due(reg, store, today="2026-10-06"))
    assert "alpha-ms-businessanalytics" in md
    assert f"[{URL4}]({URL4})" in md
    assert "从未" in md and "2" in md.splitlines()[-1]


# --- redirected saves and --known-redirect -------------------------------------

MOVED = "https://business.alpha.edu/programs/msba-admissions"


def test_known_redirect_registers_the_new_address(reg, store, tmp_path):
    src = write(tmp_path, "moved.mhtml", make_mhtml(MOVED, BODY))
    with pytest.raises(SnapshotError):
        reg_one(reg, store, src, page="pg-0004")
    row = register_manual(reg, store, "pg-0004", src, retrieved_at="2026-10-06T10:00:00Z", known_redirect=MOVED,
                          now=lambda: "2026-10-06T12:00:00Z", thresholds=T, rules={})
    assert (row["requested_url"], row["final_url"]) == (URL4, MOVED)
    assert "redirected" in row["note"].split("; ")
    assert list(reg.pages.loc[reg.pages.page_id == "pg-0004", "url"]) == [URL4]       # registry untouched
    # later captures recognise the address without the option, also via --from-dir
    (tmp_path / "later").mkdir()
    (tmp_path / "later" / "again.mhtml").write_bytes(make_mhtml(MOVED, BODY))
    registered, unmatched = register_from_dir(reg, store, tmp_path / "later", retrieved_at="2026-10-20T10:00:00Z",
                                              now=lambda: "2026-10-20T12:00:00Z", thresholds=T, rules={})
    assert [(r["page_id"], r["classification"]) for r in registered] == [("pg-0004", "unchanged")] and not unmatched


@pytest.mark.parametrize("target", ["https://other.edu/msba", "http://business.alpha.edu/x", "not a url"])
def test_known_redirect_must_be_same_site_https(reg, store, tmp_path, target):
    src = write(tmp_path, "moved.mhtml", make_mhtml(MOVED, BODY))
    with pytest.raises(SnapshotError):
        register_manual(reg, store, "pg-0004", src, retrieved_at="2026-10-06", known_redirect=target,
                        now=lambda: "2026-10-06T12:00:00Z", thresholds=T, rules={})
    assert not (store.root / "index.csv").exists()


def test_known_redirect_does_not_accept_other_addresses(reg, store, tmp_path):
    src = write(tmp_path, "else.mhtml", make_mhtml("https://business.alpha.edu/elsewhere", BODY))
    with pytest.raises(SnapshotError, match="elsewhere"):
        register_manual(reg, store, "pg-0004", src, retrieved_at="2026-10-06", known_redirect=MOVED,
                        now=lambda: "2026-10-06T12:00:00Z", thresholds=T, rules={})


def test_saved_registered_address_has_no_redirect_note(reg, store, tmp_path):
    row = reg_one(reg, store, write(tmp_path, "a.mhtml", make_mhtml(URL3, BODY)))
    assert "redirected" not in row["note"]


def test_retired_page_is_not_due(reg, store):
    reg.pages.loc[reg.pages.page_id == "pg-0004", "url_status"] = "retired"
    assert list(manual_due(reg, store, today="2026-10-06")["page_id"]) == ["pg-0003"]


# --- save instructions in manual-due (07 §5.2, 2026-10-22) ---------------------

def test_manual_due_shows_save_instructions(reg, store):
    pp = reg.program_pages
    pp.loc[pp.page_id == "pg-0003", "scope_note"] = "人工保存前先展开页面上所有折叠的问答"
    pp.loc[pp.page_id == "pg-0004", "scope_note"] = "抽取时只取面授版"           # extraction scope only: not shown
    due = manual_due(reg, store, today="2026-10-06")
    notes = dict(zip(due["page_id"], due["save_note"]))
    assert notes == {"pg-0003": "人工保存前先展开页面上所有折叠的问答", "pg-0004": ""}
    md = render_manual_due(due)
    assert "保存说明" in md and "人工保存前先展开页面上所有折叠的问答" in md and "抽取时只取面授版" not in md


def test_save_instructions_from_several_programs_are_joined_once(reg, store):
    pp = reg.program_pages
    extra = pp[pp.page_id == "pg-0003"].assign(program_id="alpha-ms-datascience")
    reg.program_pages = pd.concat([pp, extra], ignore_index=True)
    reg.program_pages.loc[reg.program_pages.page_id == "pg-0003", "scope_note"] = ["人工保存时展开 A", "人工保存时展开 A"]
    assert manual_due(reg, store, today="2026-10-06").set_index("page_id").loc["pg-0003", "save_note"] == "人工保存时展开 A"
    reg.program_pages.loc[reg.program_pages.page_id == "pg-0003", "scope_note"] = ["人工保存时展开 A", "人工保存时展开 B"]
    assert manual_due(reg, store, today="2026-10-06").set_index("page_id").loc["pg-0003", "save_note"] == \
        "人工保存时展开 A；人工保存时展开 B"



# --- data-like lines removed by domain rules (07 §6.5) -------------------------

def test_manual_run_reports_rule_losses(reg, store, tmp_path):
    body = BODY.replace("</main>", '<div class="events"><p>October 22, 2026 info session</p></div></main>')
    src = write(tmp_path, "msba.mhtml", make_mhtml(URL3, body))
    rules = {"business.alpha.edu": [{"remove_selector": ".events"}]}
    row = register_manual(reg, store, "pg-0003", src, retrieved_at="2026-10-06T10:00:00Z",
                          now=lambda: "2026-10-06T12:00:00Z", thresholds=T, rules=rules)
    report = store.report_path(row["run_id"]).read_text(encoding="utf-8")
    assert "按域名规则删除的疑似数据行" in report and "| pg-0003 | 1 |" in report
    assert "October 22, 2026" not in report                                      # counts only, no page text


def test_manual_run_without_losses_writes_no_report(reg, store, tmp_path):
    row = reg_one(reg, store, write(tmp_path, "a.mhtml", make_mhtml(URL3, BODY)))
    assert not store.report_path(row["run_id"]).exists()


def test_manual_due_takes_a_planned_date():
    import pytest

    from gradprog.cli import build_parser

    assert build_parser().parse_args(["snapshot", "manual-due"]).on is None
    assert build_parser().parse_args(["snapshot", "manual-due", "--on", "2026-11-21"]).on == "2026-11-21"
    with pytest.raises(SystemExit):
        build_parser().parse_args(["snapshot", "manual-due", "--on", "11/21"])


# --- save frequency by page type (07 §5.2, 2026-11-23) ---------------------------

@pytest.fixture
def all_manual(reg):
    """Drop the shared auto page pg-0002 so every page of alpha-ms-businessanalytics is manual."""
    pp = reg.program_pages
    reg.program_pages = pp[~((pp.program_id == "alpha-ms-businessanalytics") & (pp.page_id == "pg-0002"))]
    return reg


def cadence(due):
    return dict(zip(due["page_id"], due["cadence"]))


def test_programs_with_an_auto_page_keep_every_manual_page_biweekly(reg, store):
    assert cadence(manual_due(reg, store, today="2026-10-06")) == {"pg-0003": "每两周", "pg-0004": "每两周"}


def test_all_manual_program_saves_only_requirement_pages_biweekly(all_manual, store):
    # pg-0003 is the program home, pg-0004 the requirements page.
    assert cadence(manual_due(all_manual, store, today="2026-10-06")) == {"pg-0003": "每学期", "pg-0004": "每两周"}


@pytest.mark.parametrize("today, due", [("2026-10-20", False), ("2027-01-14", False), ("2027-01-15", True)])
def test_term_pages_are_due_from_the_next_term_date(all_manual, store, tmp_path, today, due):
    reg_one(all_manual, store, write(tmp_path, "a.mhtml", make_mhtml(URL3, BODY)), when="2026-09-01T10:00:00Z")
    assert ("pg-0003" in list(manual_due(all_manual, store, today=today)["page_id"])) is due


def test_capture_before_august_15_is_due_on_august_15(all_manual, store, tmp_path):
    reg_one(all_manual, store, write(tmp_path, "a.mhtml", make_mhtml(URL3, BODY)), when="2026-08-14T10:00:00Z")
    assert "pg-0003" not in list(manual_due(all_manual, store, today="2026-08-14")["page_id"])
    assert "pg-0003" in list(manual_due(all_manual, store, today="2026-08-15")["page_id"])


def test_manual_cadence_forces_biweekly(all_manual, store):
    p = all_manual.pages
    p.loc[p.page_id == "pg-0003", "manual_cadence"] = "biweekly"
    assert cadence(manual_due(all_manual, store, today="2026-10-06"))["pg-0003"] == "每两周"


def test_render_shows_the_frequency(all_manual, store):
    md = render_manual_due(manual_due(all_manual, store, today="2026-10-06"))
    assert "| 频率 |" in md and "每学期" in md and "每两周" in md


# --- grouped by school (07 §5.2, 2026-11-23) --------------------------------------

def test_manual_due_is_grouped_by_school_with_page_counts(reg, store):
    p = reg.programs
    p.loc[p.program_id == "alpha-ms-datascience", "fetch_method"] = "manual"   # pg-0005 becomes manual too
    due = manual_due(reg, store, today="2026-10-06")
    assert set(due["school"]) == {"Alpha"}
    md = render_manual_due(due)
    assert "## Alpha（3 页）" in md and "## alpha-ms-businessanalytics" not in md
    assert md.count("| pg-0003 |") == 1
    assert "alpha-ms-datascience" in md and "alpha-ms-businessanalytics" in md


# --- popular batch: only deadline pages biweekly (07 §5.2, 2026-12-05) ------------

@pytest.fixture
def popular(reg):
    p = reg.programs
    p.loc[p.program_id == "alpha-ms-businessanalytics", "batch"] = "popular"
    return reg


def test_popular_pages_are_termly_even_with_an_auto_page(popular, store):
    # pg-0002 is auto, so the old rule would keep both pages biweekly; pg-0004 is a requirements page.
    assert cadence(manual_due(popular, store, today="2026-10-06")) == {"pg-0003": "每学期", "pg-0004": "每学期"}


def test_popular_page_with_an_extracted_deadline_is_biweekly(popular, store):
    due = manual_due(popular, store, today="2026-10-06", deadline_pages={"pg-0004"})
    assert cadence(due) == {"pg-0003": "每学期", "pg-0004": "每两周"}


@pytest.mark.parametrize("col, value", [("page_type", "deadlines"), ("manual_cadence", "biweekly")])
def test_popular_deadline_page_types_are_biweekly(popular, store, col, value):
    popular.pages.loc[popular.pages.page_id == "pg-0003", col] = value
    assert cadence(manual_due(popular, store, today="2026-10-06"))["pg-0003"] == "每两周"


def test_page_shared_with_another_batch_keeps_the_old_rule(popular, store):
    # pg-0004 also serves the pilot program alpha-ms-datascience (not all-manual): old rule, biweekly.
    popular.program_pages = pd.concat([popular.program_pages, pd.DataFrame(
        [{"program_id": "alpha-ms-datascience", "page_id": "pg-0004", "scope_note": ""}])], ignore_index=True)
    assert cadence(manual_due(popular, store, today="2026-10-06"))["pg-0004"] == "每两周"


def test_deadline_pages_from_the_extraction_view():
    from gradprog.snapshot.manual import deadline_pages
    rows = [{"page_id": "pg-0001", "field": "deadline", "value_status": "found"},
            {"page_id": "pg-0002", "field": "deadline", "value_status": "not_mentioned"},
            {"page_id": "pg-0003", "field": "tuition_amount_usd", "value_status": "found"}]
    assert deadline_pages(rows) == {"pg-0001"}
