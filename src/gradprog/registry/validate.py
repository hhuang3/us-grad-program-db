"""Registry validation (06 §5)."""

import io
import re
import subprocess
from collections import Counter
from dataclasses import dataclass, field

import pandas as pd

from gradprog.ref.targets import GROUP_ORDER
from gradprog.registry import tables as t
from gradprog.registry.names import degree_abbreviation
from gradprog.registry.robots import crawl_allowed_for
from gradprog.registry.urls import UrlError, domain_of, normalize_url
from gradprog.util.manifest import UTC_TIMESTAMP

QUOTAS = {"ds": 25, "analytics": 25, "stats": 20, "mgmt_sci": 20, "econ": 10,
          "cs": 15, "ece": 10, "fin_eng": 10, "ieor": 8, "info_sys": 8, "biostat": 6}   # 06 §2.3
PROGRAM_ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+){2,}$")
MBA = re.compile(r"\bMBA\b|\bM\.B\.A\b\.?|master of business administration", re.IGNORECASE)
PLACEHOLDER_SEGMENT = "none"

ENUMS = {
    "programs": {"delivery_mode": t.DELIVERY_MODES, "status": t.STATUSES, "batch": t.BATCHES},
    "pages": {"page_type": t.PAGE_TYPES, "owner_level": t.OWNER_LEVELS, "url_status": t.URL_STATUSES,
              "content_format": t.CONTENT_FORMATS, "robots_allowed": t.ROBOTS_ALLOWED,
              "crawl_allowed": t.CRAWL_ALLOWED},
    "domains": {"tos_status": t.TOS_STATUSES},
}
# Enumerations where an empty value is allowed (checked elsewhere or "not yet checked").
OPTIONAL_ENUMS = {
    "programs": {"degree_type": t.DEGREE_TYPES, "exclusion_reason": t.EXCLUSION_REASONS,
                 "display_group": tuple(GROUP_ORDER), "cip_source": t.CIP_SOURCES},
    "pages": {"manual_cadence": t.MANUAL_CADENCES, "fetch_override": t.FETCH_OVERRIDES},
    "domains": {"robots_status": t.ROBOTS_STATUSES, "robots_allows_registered_paths": t.ROBOTS_SUMMARIES},
}
KEYS = {"programs": "program_id", "pages": "page_id", "domains": "domain"}

RETIRED_NOTE = re.compile(r"^retired (\S+): \S")


@dataclass
class ValidationResult:
    errors: list = field(default_factory=list)
    warnings: list = field(default_factory=list)
    report: dict = field(default_factory=dict)


def load_head_tables(repo_root, registry_rel="data/registry"):
    """Registry tables as committed in git HEAD; a table missing from HEAD maps to None.

    Returns None when repo_root is not inside a git work tree (or git is unavailable).
    """
    try:
        inside = subprocess.run(["git", "-C", str(repo_root), "rev-parse", "--is-inside-work-tree"],
                                capture_output=True, text=True)
    except FileNotFoundError:
        return None
    if inside.returncode != 0 or inside.stdout.strip() != "true":
        return None
    out = {}
    for name in t.TABLES:
        shown = subprocess.run(["git", "-C", str(repo_root), "show", f"HEAD:./{registry_rel}/{name}.csv"],
                               capture_output=True)
        out[name] = (pd.read_csv(io.BytesIO(shown.stdout), dtype=str, keep_default_na=False)
                     if shown.returncode == 0 else None)
    return out


def site_challenge_pages(url_check):
    """Page ids whose latest check-urls result was a JavaScript challenge: HTTP 202 with a final URL whose query
    has a challenge parameter (06 §5.2, 2026-11-22)."""
    if url_check is None or url_check.empty:
        return set()
    latest = url_check.drop_duplicates("page_id", keep="last")
    challenge = latest["final_url"].str.contains(r"[?&]challenge=", regex=True)
    return set(latest.loc[(latest["http_status"] == "202") & challenge, "page_id"])


def site_blocked_pages(url_check):
    """Page ids whose latest check-urls result shows the site blocking us: HTTP 403 or a JavaScript challenge
    (06 §5.2)."""
    if url_check is None or url_check.empty:
        return set()
    latest = url_check.drop_duplicates("page_id", keep="last")
    forbidden = set(latest.loc[(latest["result"] == "error") & (latest["http_status"] == "403"), "page_id"])
    return forbidden | site_challenge_pages(url_check)


def _crawl_reason(robots_allowed, robots_status, tos_status, blocked_403, challenge=False, override=False):
    if robots_allowed == "not_checked":
        return "not_checked"
    if robots_allowed == "no":
        return "robots_unavailable" if robots_status == "error" else "robots_disallowed"
    if tos_status != "no_restriction":
        return "tos"
    if challenge:
        return "site_challenge"
    if blocked_403:
        return "site_blocked_403"
    if override:
        return "manual_override"
    return "stale"


class _Crawl:
    """Effective crawlability: crawl_allowed and not blocked (HTTP 403 or a JavaScript challenge) by check-urls."""

    def __init__(self, registry, url_check):
        self.tos = dict(zip(registry.domains["domain"], registry.domains["tos_status"]))
        self.robots = dict(zip(registry.domains["domain"], registry.domains["robots_status"]))
        self.blocked = site_blocked_pages(url_check)
        self.challenge = site_challenge_pages(url_check)

    def ok(self, page_id, page):
        return (page["crawl_allowed"] == "true" and page_id not in self.blocked
                and page.get("fetch_override", "") != "manual")   # 06 §3.2 (2026-12-05)

    def reason(self, page_id, page):
        return _crawl_reason(page["robots_allowed"], self.robots.get(page["domain"]), self.tos.get(page["domain"]),
                             page_id in self.blocked, page_id in self.challenge,
                             page.get("fetch_override", "") == "manual")


def _check_columns(registry, errors):
    for name in t.TABLES:
        cols = list(registry.table(name).columns)
        if cols != t.COLUMNS[name]:
            errors.append(f"{name}.csv: columns must be {t.COLUMNS[name]}, got {cols}")


def _check_keys(registry, errors):
    for name, key in KEYS.items():
        df = registry.table(name)
        for k in sorted(set(df.loc[df[key].duplicated(), key])):
            errors.append(f"{name}: duplicate {key} {k}")
    pages = registry.pages
    for u in sorted(set(pages.loc[pages["url"].duplicated(), "url"])):
        errors.append(f"pages: duplicate url {u}")
    pp = registry.program_pages[["program_id", "page_id"]]
    for pid, page in pp[pp.duplicated()].drop_duplicates().itertuples(index=False):
        errors.append(f"program_pages: duplicate link {pid} -> {page}")


def _check_values(registry, errors):
    for name in ("programs", "pages", "domains"):
        df, key = registry.table(name), KEYS[name]
        for col, allowed in ENUMS.get(name, {}).items():
            for k, v in zip(df[key], df[col]):
                if v not in allowed:
                    errors.append(f"{name}: {k}: {col}={v!r} not in {list(allowed)}")
        for col, allowed in OPTIONAL_ENUMS.get(name, {}).items():
            for k, v in zip(df[key], df[col]):
                if v and v not in allowed:
                    errors.append(f"{name}: {k}: {col}={v!r} not in {list(allowed)}")
    for name in ("programs", "pages"):
        df, key = registry.table(name), KEYS[name]
        for k, v in zip(df[key], df["added_at"]):
            if not t.is_date(v):
                errors.append(f"{name}: {k}: added_at={v!r} is not a valid YYYY-MM-DD date")
    pp = registry.program_pages
    for pid, page, note in zip(pp["program_id"], pp["page_id"], pp["scope_note"]):
        if "\n" in note or "\r" in note:
            errors.append(f"program_pages: {pid} -> {page}: scope_note must be a single line")
    retired = set(registry.pages.loc[registry.pages["url_status"] == "retired", "page_id"])
    for pid, page, note in zip(pp["program_id"], pp["page_id"], pp["scope_note"]):
        m = RETIRED_NOTE.match(note)
        if page in retired and not (m and t.is_date(m.group(1))):
            errors.append(f"program_pages: {pid} -> {page}: retired page needs scope_note "
                          f"'retired YYYY-MM-DD: <reason>', got {note!r}")
    d = registry.domains
    for k, v in zip(d["domain"], d["robots_checked_at"]):
        if v and not UTC_TIMESTAMP.match(v):
            errors.append(f"domains: {k}: robots_checked_at={v!r} is not UTC YYYY-MM-DDTHH:MM:SSZ")


def _check_display_names(registry, errors, warnings):
    """06 §3.1 (2026-11-22): school short names, and the degree name for degree_type = other."""
    by_school = {}
    for r in registry.programs.itertuples(index=False):
        pid = r.program_id
        names = (r.institution_short, r.institution_name_zh)
        if any(names):
            first = by_school.setdefault(r.unitid, (pid, names))
            if first[1] != names:
                errors.append(f"programs: {pid}: institution_short / institution_name_zh differ from {first[0]} "
                              "at the same institution")
        if r.status == "selected" and not r.institution_short.strip():
            errors.append(f"programs: {pid}: institution_short is required when status=selected")
        if r.degree_label and r.degree_type != "other":
            errors.append(f"programs: {pid}: degree_label is only for degree_type=other")
        if (r.status == "selected" and r.degree_type == "other" and not r.degree_label
                and not degree_abbreviation(r.program_name)):
            errors.append(f"programs: {pid}: no degree abbreviation in program_name; fill degree_label, such as MQE")


CIP_CODE = re.compile(r"^\d{2}\.\d{4}$")


def _non_target_exception(r):
    """06 §2.9 (2026-12-05): an owner-approved CIP outside the targets has no cip_group and a display group."""
    return r.cip_group == "" and bool(r.display_group) and bool(r.cip_source)


def _check_non_target(r, schools, errors):
    pid = r.program_id
    if r.unitid not in schools:
        errors.append(f"programs: {pid}: unitid {r.unitid!r} is not a school in candidates.csv (06 §2.9)")
    elif r.institution_name != schools[r.unitid]:
        errors.append(f"programs: {pid}: institution_name={r.institution_name!r} differs from candidates.csv "
                      f"({schools[r.unitid]!r})")
    if not CIP_CODE.match(r.cip_code):
        errors.append(f"programs: {pid}: cip_code={r.cip_code!r} must look like NN.NNNN")


def _check_programs(registry, candidates, errors):
    cand = candidates.set_index(["unitid", "cip_code"])
    schools = dict(zip(candidates["unitid"], candidates["institution_name"]))
    for r in registry.programs.itertuples(index=False):
        pid = r.program_id
        key = (r.unitid, r.cip_code)
        if key not in cand.index and _non_target_exception(r):
            _check_non_target(r, schools, errors)
        elif key not in cand.index:
            errors.append(f"programs: {pid}: (unitid, cip_code)={key} is not a row of candidates.csv")
        else:
            row = cand.loc[key]
            for col in ("cip_group", "institution_name"):
                if getattr(r, col) != row[col]:
                    errors.append(f"programs: {pid}: {col}={getattr(r, col)!r} differs from candidates.csv "
                                  f"({row[col]!r})")
        if r.display_group and r.display_group == r.cip_group:
            errors.append(f"programs: {pid}: display_group={r.display_group!r} equals cip_group; leave it empty")
        if r.display_group and not r.cip_source:
            errors.append(f"programs: {pid}: cip_source is required with a display_group (06 §3.1)")
        if r.status == "excluded":
            if not r.exclusion_reason:
                errors.append(f"programs: {pid}: excluded rows need an exclusion_reason")
        elif r.exclusion_reason:
            errors.append(f"programs: {pid}: exclusion_reason must be empty when status={r.status}")
        if r.status in ("selected", "excluded") and not r.selection_note.strip():
            errors.append(f"programs: {pid}: selection_note is required when status={r.status}")
        if r.status == "selected":
            if r.fetch_method not in t.FETCH_METHODS:
                errors.append(f"programs: {pid}: fetch_method={r.fetch_method!r} must be one of {list(t.FETCH_METHODS)}")
        elif r.fetch_method:
            errors.append(f"programs: {pid}: fetch_method must be empty when status={r.status}")
        if (r.intake_terms or r.status == "selected") and not _valid_intake_terms(r.intake_terms):
            errors.append(f"programs: {pid}: intake_terms={r.intake_terms!r} must be one or more of "
                          f"{list(t.INTAKE_TERMS)} joined by ';' in that order"
                          + (" (required when status=selected)" if r.status == "selected" else ""))

        placeholder = r.status == "excluded" and r.exclusion_reason == "not_found"
        if not PROGRAM_ID.match(pid):
            errors.append(f"programs: {pid}: program_id must match {PROGRAM_ID.pattern}")
            continue
        segment = pid.split("-")[1]
        if placeholder:
            if segment != PLACEHOLDER_SEGMENT:
                errors.append(f"programs: {pid}: not_found placeholder ids use '{PLACEHOLDER_SEGMENT}' "
                              "as the second segment")
        else:
            if not r.program_name.strip() or not r.degree_type:
                errors.append(f"programs: {pid}: program_name and degree_type are required")
            elif segment != r.degree_type:
                errors.append(f"programs: {pid}: second segment '{segment}' must equal degree_type "
                              f"'{r.degree_type}'")


def _valid_intake_terms(value):
    """06 §3.1: one or more of fall / spring / summer, ';'-joined, in that order, no repeats."""
    terms = value.split(";")
    return bool(value) and all(x in t.INTAKE_TERMS for x in terms) and \
        terms == sorted(set(terms), key=t.INTAKE_TERMS.index)


def _check_pages(registry, errors):
    domains = set(registry.domains["domain"])
    for r in registry.pages.itertuples(index=False):
        if not t.PAGE_ID.match(r.page_id):
            errors.append(f"pages: {r.page_id}: page_id must look like pg-0001")
        try:
            norm = normalize_url(r.url)
        except UrlError as e:
            errors.append(f"pages: {r.page_id}: {e}")
            continue
        if norm != r.url:
            errors.append(f"pages: {r.page_id}: url is not normalized (expected {norm})")
        if domain_of(norm) != r.domain:
            errors.append(f"pages: {r.page_id}: domain={r.domain!r} does not match url ({domain_of(norm)})")
        if r.domain not in domains:
            errors.append(f"pages: {r.page_id}: domain {r.domain} is not in domains.csv")
    expected = crawl_allowed_for(registry.pages, registry.domains)
    for pid, have, want in zip(registry.pages["page_id"], registry.pages["crawl_allowed"], expected):
        if have in t.CRAWL_ALLOWED and have != want:
            errors.append(f"pages: {pid}: crawl_allowed={have} is stale (expected {want}); "
                          "run `gradprog registry derive`")
    programs, pages = set(registry.programs["program_id"]), set(registry.pages["page_id"])
    for pid, page in registry.program_pages[["program_id", "page_id"]].itertuples(index=False):
        if pid not in programs:
            errors.append(f"program_pages: program_id {pid} is not in programs.csv")
        if page not in pages:
            errors.append(f"program_pages: page_id {page} is not in pages.csv")


def _check_previous(registry, previous, errors):
    for name, key in KEYS.items():
        before = previous.get(name)
        if before is None:
            continue
        gone = sorted(set(before[key]) - set(registry.table(name)[key]))
        for k in gone:
            errors.append(f"{name}: {key} {k} exists in git HEAD but was deleted (rows are never deleted)")
    before = previous.get("pages")
    if before is not None:
        now = dict(zip(registry.pages["page_id"], registry.pages["added_at"]))
        for pid, added in zip(before["page_id"], before["added_at"]):
            if pid in now and now[pid] != added:
                errors.append(f"pages: {pid}: added_at changed from {added} to {now[pid]}")


def _check_selected(registry, ready, batch, errors, warnings, blocked, crawl, manual):
    # Duplicate page_ids are reported by _check_keys; look up the first occurrence here.
    pages = registry.pages.drop_duplicates("page_id").set_index("page_id")
    links = registry.program_pages.groupby("program_id")["page_id"].apply(list).to_dict()
    for r in registry.programs[registry.programs["status"] == "selected"].itertuples(index=False):
        pid = r.program_id
        strict = ready and r.batch == batch
        if r.delivery_mode == "online":
            errors.append(f"programs: {pid}: selected program is online-only (delivery_mode=online)")
        elif r.delivery_mode == "unknown":
            (errors if strict else warnings).append(f"programs: {pid}: delivery_mode is unknown; confirm it")
        if MBA.search(f"{r.program_name} {r.degree_type}"):
            warnings.append(f"programs: {pid}: program_name looks like an MBA ({r.program_name!r}); confirm it")
        linked = [p for p in links.get(pid, []) if p in pages.index and pages.loc[p, "url_status"] != "retired"]
        types = {pages.loc[p, "page_type"] for p in linked}
        if "program_home" not in types:
            errors.append(f"programs: {pid}: selected program needs a program_home page")
        if not types & {"admissions", "requirements"}:
            errors.append(f"programs: {pid}: selected program needs an admissions or requirements page")
        for p in linked:
            page = pages.loc[p]
            if page["url_status"] != "confirmed":
                (errors if strict else warnings).append(f"programs: {pid}: page {p} is still {page['url_status']}")
            if strict and not crawl.ok(p, page):
                reason = crawl.reason(p, page)
                blocked[p] = {"page_id": p, "domain": page["domain"], "reason": reason}
                if page["page_type"] == "program_home" and r.fetch_method == "auto":
                    errors.append(f"programs: {pid}: program_home page {p} is not crawlable ({reason}); "
                                  "fetch_method=auto requires it")
        if strict and r.fetch_method == "manual":
            manual.append(pid)


def _report(registry, crawl):
    progs = registry.programs
    sel = progs[progs["status"] == "selected"]
    shown = progs["display_group"].where(progs["display_group"] != "", progs["cip_group"])   # 06 §2.8
    sel_shown = shown[sel.index]
    quota = {g: {"target": QUOTAS[g], "selected": int((sel_shown == g).sum()),
                 "pilot": int(((sel_shown == g) & (sel["batch"] == "pilot")).sum()),
                 **{b: int(((sel_shown == g) & (sel["batch"] == b)).sum()) for b in ("main", "expansion", "popular")}}
             for g in GROUP_ORDER}
    status_counts = {g: {s: int(((shown == g) & (progs["status"] == s)).sum()) for s in t.STATUSES}
                     for g in GROUP_ORDER}
    reasons = dict(Counter(progs.loc[progs["status"] == "excluded", "exclusion_reason"]))
    tos = crawl.tos
    pages = registry.pages
    blocked = [{"page_id": row.page_id, "domain": row.domain, "reason": crawl.reason(row.page_id, row._asdict())}
               for row in pages.itertuples(index=False)
               if row.url_status != "retired" and not crawl.ok(row.page_id, row._asdict())]
    link_counts = registry.program_pages.groupby("page_id")["program_id"].nunique()
    return {
        "quota": quota,
        "status_counts": status_counts,
        "exclusion_reasons": reasons,
        "crawl_blocked_pages": blocked,
        "tos_not_ok_domains": sorted(d for d, s in tos.items() if s != "no_restriction"),
        "shared_pages": int((link_counts > 1).sum()),
        "graduate_school_pages": int((pages["owner_level"] == "graduate_school").sum()),
    }


def validate(registry, candidates, previous=None, ready=False, batch=None, url_check=None):
    result = ValidationResult()
    _check_columns(registry, result.errors)
    if result.errors:
        return result
    _check_keys(registry, result.errors)
    _check_values(registry, result.errors)
    _check_programs(registry, candidates, result.errors)
    _check_display_names(registry, result.errors, result.warnings)
    _check_pages(registry, result.errors)
    if previous:
        _check_previous(registry, previous, result.errors)
    crawl = _Crawl(registry, url_check)
    if ready and url_check is None:
        result.warnings.append("url_check.csv not available: site blocking (HTTP 403) was not checked; "
                               "run `gradprog registry check-urls`")
    blocked, manual = {}, []
    _check_selected(registry, ready, batch, result.errors, result.warnings, blocked, crawl, manual)
    result.report = _report(registry, crawl)
    if ready:
        result.report["ready_crawl_blocked"] = list(blocked.values())
        result.report["ready_manual_programs"] = manual
    return result
