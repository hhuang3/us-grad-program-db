"""Command line entry point: `uv run gradprog <command>`."""

import argparse
import os
import sys
from datetime import date
from pathlib import Path

from gradprog.util.download import DownloadError, Downloader, register_manual

REPO = Path(__file__).resolve().parents[2]
RAW = REPO / "data" / "raw"
MANIFEST = REPO / "data" / "manifest" / "manifest.csv"
REGISTRY = REPO / "data" / "registry"
CANDIDATES = REPO / "data" / "ref" / "candidates.csv"
SNAPSHOTS = REPO / "data" / "snapshots"
EXTRACTION = REPO / "data" / "extraction"
GOLD_SET = REPO / "data" / "gold" / "gold_set_v1.csv"
EXTRACTION_STATS = REPO / "data" / "extraction_stats"
REF = REPO / "data" / "ref"


def cmd_register_manual(args):
    path = register_manual(args.source, args.url, args.file, args.retrieved_at, args.notes, RAW, MANIFEST)
    print(f"registered {path}")


def cmd_download(args):
    from gradprog.ref.sources import DOWNLOADS

    unknown = [s for s in args.sources if s not in DOWNLOADS]
    if unknown:
        raise DownloadError(f"no automatic download for {unknown}; known: {sorted(DOWNLOADS)}")
    d = Downloader(RAW, MANIFEST)
    for source in args.sources:
        for url in DOWNLOADS[source]:
            path = d.fetch(source, url)
            print(f"{source}: {path.relative_to(REPO)} ({path.stat().st_size:,} bytes)")


def cmd_build(args):
    from gradprog.ref.build import build

    build(REPO, only=args.tables or None)


def cmd_registry(args):
    import pandas as pd

    from gradprog.registry import tables
    from gradprog.registry.robots import check_robots
    from gradprog.registry.validate import load_head_tables, validate
    from gradprog.registry.worksheet import build_worksheet, write_worksheet

    if args.registry_command == "init":
        tables.init_registry(REGISTRY)
        print(f"created empty registry tables in {REGISTRY.relative_to(REPO)}")
        return
    if args.registry_command == "worksheet":
        candidates = pd.read_csv(CANDIDATES, dtype=str, keep_default_na=False)
        path = Path(args.out) if args.out else REGISTRY / "selection_worksheet.csv"
        ws = build_worksheet(candidates, groups=args.groups.split(",") if args.groups else None)
        write_worksheet(ws, path, force=args.force)
        print(f"wrote {path} ({len(ws):,} rows)")
        return
    if args.registry_command in ("add-program", "apply-review"):
        _registry_batch(args)
        return

    reg = tables.load_registry(REGISTRY)
    if args.registry_command == "add-page":
        from datetime import datetime, timezone

        added = args.added_at or datetime.now(timezone.utc).date().isoformat()
        pid = tables.add_page(reg, args.url, args.type, args.owner, args.format, args.program, added,
                              url_status=args.status)
        tables.save_registry(reg, REGISTRY)
        print(f"added {pid}")
    elif args.registry_command == "derive":
        tables.save_registry(tables.derive(reg), REGISTRY)
        print("recomputed derived columns")
    elif args.registry_command == "check-robots":
        check_robots(reg)
        tables.save_registry(reg, REGISTRY)
        d = reg.domains
        for row in d.itertuples(index=False):
            print(f"{row.domain}: {row.robots_status}, registered paths: {row.robots_allows_registered_paths}")
    elif args.registry_command == "check-urls":
        from collections import Counter

        from gradprog.registry.url_check import check_urls, merge_url_check, write_url_check

        result = check_urls(reg, page_ids=args.page)
        path = REGISTRY / "url_check.csv"
        write_url_check(merge_url_check(path, result) if args.page else result, path)
        print(f"wrote {path.relative_to(REPO)}: {dict(Counter(result['result']))}")
        for r in result[result["result"] != "ok"].itertuples(index=False):
            print(f"  {r.page_id} {r.result} {r.http_status} {r.final_url}")
    elif args.registry_command == "validate":
        candidates = pd.read_csv(CANDIDATES, dtype=str, keep_default_na=False)
        previous = load_head_tables(REPO)
        uc_path = REGISTRY / "url_check.csv"
        url_check = pd.read_csv(uc_path, dtype=str, keep_default_na=False) if uc_path.exists() else None
        result = validate(reg, candidates, previous=previous, ready=args.ready, batch=args.batch,
                          url_check=url_check)
        if previous is None:
            result.warnings.append("not inside a git work tree: skipped the no-deletion check")
        _print_validation(result)
        if result.errors:
            raise SystemExit(1)


def _registry_batch(args):
    """06 §8: add-program and apply-review."""
    from datetime import datetime, timezone

    import pandas as pd

    from gradprog.registry import batch, tables
    from gradprog.registry.robots import check_robots
    from gradprog.registry.url_check import check_urls, merge_url_check
    from gradprog.registry.validate import validate

    today = args.on or datetime.now(timezone.utc).date().isoformat()
    reg = tables.load_registry(REGISTRY)
    candidates = pd.read_csv(CANDIDATES, dtype=str, keep_default_na=False)
    uc_path = REGISTRY / "url_check.csv"
    if args.registry_command == "add-program":
        proposals = batch.read_proposals(args.source)
        result = batch.add_programs(reg, proposals, candidates, today, batch=args.batch)
        tables.save_registry(reg, REGISTRY)
        print(f"registered {len(result.new_programs)} programs, {len(result.new_pages)} pages, "
              f"{len(result.new_domains)} new domains; reused {len(result.reused)} links, "
              f"page additions {len(result.page_additions)}")
        if result.robots_domains:
            check_robots(reg, domains=result.robots_domains)
            tables.save_registry(reg, REGISTRY)
            print(f"robots.txt checked for {len(result.robots_domains)} domains of new pages")
        if result.new_pages:
            checked = check_urls(reg, page_ids=result.new_pages)
            from gradprog.registry.url_check import write_url_check
            write_url_check(merge_url_check(uc_path, checked), uc_path)
            print("url check:", dict(checked["result"].value_counts()))
        url_check = pd.read_csv(uc_path, dtype=str, keep_default_na=False) if uc_path.exists() else None
        out = Path(args.review) if args.review else REGISTRY / f"review_{today}.md"
        if out.exists() and not args.force:
            raise SystemExit(f"{out} already exists (it may hold your decisions); use --force to overwrite")
        out.write_text(batch.write_review(reg, candidates, proposals, url_check, today, title=args.title or ""),
                       encoding="utf-8")
        print(f"wrote {out}")
        return
    url_check = pd.read_csv(uc_path, dtype=str, keep_default_na=False) if uc_path.exists() else None
    path = Path(args.review_file)
    review = batch.parse_review(path.read_text(encoding="utf-8"))
    summary = batch.apply_review(reg, review, url_check, today, source=path.name)
    tables.save_registry(reg, REGISTRY)
    for key, value in summary.items():
        print(f"{key}: {value}")
    progs = reg.programs.set_index("program_id")
    batches = sorted({progs.loc[pid, "batch"] for pid in review.programs if pid in progs.index}
                     & set(tables.REVIEW_BATCHES)) or ["expansion"]
    failed = False
    for b in batches:   # 06 §8.3: every batch of the reviewed programs (2026-12-05)
        print(f"--- validate --ready --batch {b}")
        result = validate(reg, candidates, ready=True, batch=b, url_check=url_check)
        _print_validation(result)
        failed = failed or bool(result.errors)
    if failed:
        raise SystemExit(1)


def _print_validation(result):
    for e in result.errors:
        print(f"ERROR   {e}")
    for w in result.warnings:
        print(f"WARNING {w}")
    rep = result.report
    if rep:
        print("\nquota (selected / target, pilot + main):")
        for g, q in rep["quota"].items():
            print(f"  {g:<10} {q['selected']:>3} / {q['target']:<3} ({q['pilot']} + {q['main']})")
        print("status counts:", rep["status_counts"])
        print("exclusion reasons:", rep["exclusion_reasons"] or "none")
        print(f"pages shared by several programs: {rep['shared_pages']}; "
              f"graduate_school pages: {rep['graduate_school_pages']}")
        print("domains with tos_status != no_restriction:", rep["tos_not_ok_domains"] or "none")
        blocked = rep.get("ready_crawl_blocked", rep["crawl_blocked_pages"])
        label = "ready-batch pages not crawlable" if "ready_crawl_blocked" in rep else "pages not crawlable"
        print(f"{label}: {len(blocked)}")
        for b in blocked:
            print(f"  {b['page_id']} {b['domain']} ({b['reason']})")
        if "ready_manual_programs" in rep:
            print(f"ready-batch programs with fetch_method=manual: {len(rep['ready_manual_programs'])}")
            for pid in rep["ready_manual_programs"]:
                print(f"  {pid}")
    print(f"\n{len(result.errors)} error(s), {len(result.warnings)} warning(s)")


def _deadline_pages():
    """Pages whose current extraction found a deadline (07 §5.2, 2026-12-05); empty before the first extraction."""
    import csv

    from gradprog.snapshot.manual import deadline_pages

    path = EXTRACTION / "derived" / "current.csv"
    if not path.exists():
        return frozenset()
    with path.open(encoding="utf-8", newline="") as f:
        return frozenset(deadline_pages(csv.DictReader(f)))


def _url_check():
    import pandas as pd

    path = REGISTRY / "url_check.csv"
    return pd.read_csv(path, dtype=str, keep_default_na=False) if path.exists() else None


def cmd_snapshot(args):
    from collections import Counter

    from gradprog.registry.tables import load_registry
    from gradprog.snapshot.store import SnapshotStore

    store = SnapshotStore(SNAPSHOTS)
    if args.snapshot_command == "backup":
        from gradprog.snapshot.backup import backup

        print(backup(SNAPSHOTS, args.dest))
        return
    reg = load_registry(REGISTRY)
    if args.snapshot_command == "run":
        from gradprog.snapshot.fetch import run_auto

        from gradprog.snapshot.fetch import NetworkUnavailable

        try:
            result = run_auto(reg, store, page_ids=args.page, dry_run=args.dry_run, url_check=_url_check(),
                              deadline_pages=_deadline_pages())
        except NetworkUnavailable as e:   # 07 §5.1: skip quietly; the next scheduled run tries again
            print(f"run skipped: {e}")
            return 75
        if args.dry_run:
            print(f"dry run: {len(result.planned)} page(s) would be requested")
            for p in result.planned:
                print(f"  {p['page_id']}  {p['url']}  (robots: {p['robots_url']})")
            return
        print(f"{result.run_id}: {result.counts}")
        print(f"report: {result.report_path.relative_to(REPO)}")
    elif args.snapshot_command == "manual-due":
        from datetime import datetime, timezone

        from gradprog.snapshot.manual import manual_due, render_manual_due

        today = args.on or datetime.now(timezone.utc).date().isoformat()
        due = manual_due(reg, store, today=today, url_check=_url_check(), deadline_pages=_deadline_pages())
        path = SNAPSHOTS / "manual_due.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_manual_due(due), encoding="utf-8")
        print(f"wrote {path.relative_to(REPO)}: {len(due)} page(s) due")
    elif args.snapshot_command == "register-manual":
        from gradprog.snapshot.manual import register_from_dir, register_manual

        if args.from_dir:
            if args.page or args.file or args.known_redirect:
                raise ValueError("--from-dir cannot be combined with --page/--file/--known-redirect")
            rows, unmatched = register_from_dir(reg, store, args.from_dir, retrieved_at=args.retrieved_at,
                                                url_check=_url_check())
            print(f"registered {len(rows)} file(s): {dict(Counter(r['classification'] for r in rows))}")
            from gradprog.snapshot.report import new_rule_losses

            if new_rule_losses(rows):   # 07 §6.5: only reminders outside the known baseline
                print("new: domain rules removed data-like lines; see the run report in data/snapshots/reports/")
            for u in unmatched:
                print(f"  NOT REGISTERED {u['file']}: {u['reason']}")
        else:
            if not (args.page and args.file):
                raise ValueError("use --page and --file, or --from-dir")
            row = register_manual(reg, store, args.page, args.file, retrieved_at=args.retrieved_at,
                                  url_check=_url_check(), known_redirect=args.known_redirect)
            print(f"{row['snapshot_id']}: {row['classification']} {row['note']}")
            from gradprog.snapshot.report import new_rule_losses

            if new_rule_losses([row]):   # 07 §6.5: only reminders outside the known baseline
                print(f"new: domain rules removed {row['rule_losses']} data-like line(s); see the run report")
    elif args.snapshot_command == "renormalize":
        from gradprog.snapshot.renormalize import renormalize

        rows = renormalize(reg, store)
        print(f"renormalized {len(rows)} snapshot(s): {dict(Counter(r['classification'] for r in rows))}")
        from gradprog.snapshot.report import new_rule_losses

        flagged = new_rule_losses(rows)
        if flagged:   # 07 §6.5: only reminders outside the known baseline
            print(f"new: domain rules removed data-like lines on {len(flagged)} snapshot(s) "
                  f"({sum(r['rule_losses'] for r in flagged)} lines); see data/snapshots/reports/")


def cmd_extract(args):
    from collections import Counter
    from datetime import datetime, timezone

    from gradprog.extract.llm import AnthropicClient
    from gradprog.extract.pipeline import (
        estimate_usd, key_expiry_warning, make_plan, rebuild_view, render_summary, replay, run_extract,
    )
    from gradprog.extract.evaluate import run_evaluation
    from gradprog.extract.prompt import load_settings
    from gradprog.extract.store import ExtractionStore
    from gradprog.ref.stem import StemReference
    from gradprog.registry.tables import load_registry
    from gradprog.snapshot.store import SnapshotStore
    from gradprog.util.awake import keep_awake

    registry, snapshots = load_registry(REGISTRY), SnapshotStore(SNAPSHOTS)
    store, settings = ExtractionStore(EXTRACTION, EXTRACTION_STATS), load_settings()
    warning = key_expiry_warning(settings, datetime.now(timezone.utc).date())
    if warning:
        print(f"warning: {warning}", file=sys.stderr)
    pages = set(args.pages.split(",")) if getattr(args, "pages", None) else None
    if args.extract_command == "plan":
        plan = make_plan(registry, snapshots, store, settings, pages)
        print(dict(Counter(c.action for c in plan)))
        print(f"model {settings['model']}; upper estimate ${estimate_usd(plan, settings):.2f}; "
              f"spent ${store.spent_usd():.2f} of ${settings['max_usd']:.2f}")
    elif args.extract_command == "replay":
        print(f"replayed {replay(registry, snapshots, store, settings, StemReference.load(REF))} call(s)")
    elif args.extract_command == "evaluate":
        print(run_evaluation(args.gold, rebuild_view(registry, store, settings), snapshots.read_index(), args.label,
                             EXTRACTION_STATS, EXTRACTION / "derived"))
    elif args.extract_command == "summary":
        print(render_summary(rebuild_view(registry, store, settings), pages))
    elif args.extract_command == "run":
        key = os.environ.get("ANTHROPIC_API_KEY")
        if not key:
            raise ValueError("ANTHROPIC_API_KEY is not set; run: set -a; . ~/.config/gradprog/env; set +a")
        with keep_awake():
            result = run_extract(registry, snapshots, store, AnthropicClient(key), settings, pages, args.retry_failed,
                                 args.limit, args.max_usd, StemReference.load(REF))
        run = result["run"]
        print(f"{run['run_id']}: {run['calls']} call(s), {dict(result['counts'])}")
        print(f"tokens: input {run['input_tokens']}, cache write {run['cache_write_tokens']}, "
              f"cache read {run['cache_read_tokens']}, output {run['output_tokens']}")
        print(f"cost ${run['usd']:.4f}; total ${result['spent_usd']:.4f} of ${result['cap_usd']:.2f}")


def cmd_export(args):
    from datetime import datetime, timezone

    import pandas as pd

    from gradprog.export.links import anchors, resolve
    from gradprog.export.workbook import build, read_csv, write
    from gradprog.snapshot.store import SnapshotStore
    from gradprog.registry.tables import load_registry

    on = args.on or datetime.now(timezone.utc).date().isoformat()
    index = pd.read_csv(SNAPSHOTS / "index.csv", dtype=str, keep_default_na=False)
    snapshots = index.drop_duplicates("snapshot_id", keep="last").set_index("snapshot_id")
    cache = {}

    def link_of(row):
        """10 §3.1: the page a reference names, from the stored raw snapshot of the page that names it."""
        sid = row["snapshot_id"]
        if sid not in cache:
            meta = snapshots.loc[sid]
            path = SnapshotStore(SNAPSHOTS).raw_path(row["page_id"], sid, meta["content_type"])
            cache[sid] = anchors(path.read_bytes(), meta["content_type"], meta["final_url"] or meta["requested_url"]) \
                if path.exists() else []
        return resolve(row.get("reference_target"), cache[sid])

    sheets, counts = build(read_csv(EXTRACTION / "derived" / "current.csv"), load_registry(REGISTRY), index,
                           read_csv(REPO / "data" / "changes" / "change_log.csv"), on,
                           read_csv(REPO / "data" / "gold" / "gold_set_v1.csv"), link_of, args.audience)
    path = args.out or REPO / "data" / "exports" / f"{args.audience}_{on}.xlsx"
    write(sheets, path)
    print(f"wrote {path}")
    print(counts)


def build_parser():
    p = argparse.ArgumentParser(prog="gradprog")
    sub = p.add_subparsers(dest="command", required=True)

    r = sub.add_parser("register-manual", help="register a manually downloaded raw file (01 §7.2)")
    r.add_argument("--source", required=True)
    r.add_argument("--url", required=True, help="official URL of the file")
    r.add_argument("--file", required=True, type=Path)
    r.add_argument("--retrieved-at", required=True, help="UTC YYYY-MM-DDTHH:MM:SSZ, or YYYY-MM-DD")
    r.add_argument("--notes", required=True)
    r.set_defaults(func=cmd_register_manual)

    d = sub.add_parser("download", help="download raw files for the given sources (01 §7.1)")
    d.add_argument("sources", nargs="+")
    d.set_defaults(func=cmd_download)

    b = sub.add_parser("build", help="parse the latest raw files into data/ref")
    b.add_argument("tables", nargs="*")
    b.set_defaults(func=cmd_build)

    reg = sub.add_parser("registry", help="Phase 2 source registry (06)")
    rsub = reg.add_subparsers(dest="registry_command", required=True)
    rsub.add_parser("init", help="create the four empty registry tables")
    w = rsub.add_parser("worksheet", help="write data/registry/selection_worksheet.csv")
    w.add_argument("--groups", help="comma-separated cip_group values to include (06 §7)")
    w.add_argument("--out", help="output path (default data/registry/selection_worksheet.csv)")
    w.add_argument("--force", action="store_true", help="overwrite an existing worksheet")
    a = rsub.add_parser("add-page", help="register one page and link it to programs")
    a.add_argument("--url", required=True)
    a.add_argument("--type", required=True, help="page_type")
    a.add_argument("--owner", required=True, help="owner_level")
    a.add_argument("--format", default="html", help="content_format (html/pdf)")
    a.add_argument("--program", required=True, action="append", help="program_id; repeat for shared pages")
    a.add_argument("--status", default="proposed", help="url_status")
    a.add_argument("--added-at", help="YYYY-MM-DD (default: today, UTC)")
    rsub.add_parser("derive", help="recompute derived columns (domain, crawl_allowed)")
    ap = rsub.add_parser("add-program", help="register programs and pages from a proposals file (06 §8.1)")
    ap.add_argument("--from", dest="source", required=True, help="proposals CSV")
    ap.add_argument("--review", help="review checklist path (default data/registry/review_<date>.md)")
    ap.add_argument("--title", help="subtitle of the review checklist")
    ap.add_argument("--on", help="registration date (default today, UTC)")
    ap.add_argument("--force", action="store_true", help="overwrite an existing review checklist")
    ap.add_argument("--batch", choices=["expansion", "popular"], default="expansion",
                    help="batch of the new programs (06 §2.8, §2.9)")
    ar = rsub.add_parser("apply-review", help="apply the decisions in a review checklist (06 §8.3)")
    ar.add_argument("review_file")
    ar.add_argument("--on", help="decision date (default today, UTC)")
    rsub.add_parser("check-robots", help="check robots.txt for every domain")
    cu = rsub.add_parser("check-urls", help="status codes and redirects of proposed pages (writes url_check.csv)")
    cu.add_argument("--page", action="append", help="only check this page_id (repeatable)")
    v = rsub.add_parser("validate", help="validate the registry")
    v.add_argument("--ready", action="store_true", help="Phase 3 readiness checks")
    v.add_argument("--batch", choices=["pilot", "main", "expansion", "popular"], help="batch for --ready")
    reg.set_defaults(func=cmd_registry)

    snap = sub.add_parser("snapshot", help="Phase 3 snapshots and change detection (07)")
    ssub = snap.add_subparsers(dest="snapshot_command", required=True)
    sr = ssub.add_parser("run", help="fetch automatically captured pages")
    sr.add_argument("--page", action="append", help="only this page_id (repeatable)")
    sr.add_argument("--dry-run", action="store_true", help="list the pages that would be requested")
    md = ssub.add_parser("manual-due", help="write data/snapshots/manual_due.md")
    md.add_argument("--on", type=lambda s: date.fromisoformat(s).isoformat(),
                    help="list what is due on this date (YYYY-MM-DD), such as the planned capture day; default today (UTC)")
    sm = ssub.add_parser("register-manual", help="register browser-saved .mhtml/.pdf files")
    sm.add_argument("--page")
    sm.add_argument("--file", type=Path)
    sm.add_argument("--from-dir", type=Path)
    sm.add_argument("--retrieved-at", help="UTC YYYY-MM-DDTHH:MM:SSZ or YYYY-MM-DD; default: file time")
    sm.add_argument("--known-redirect", help="new address the site redirects this page to (07 §5.2)")
    ssub.add_parser("renormalize", help="re-normalize stored snapshots under the current normalizer version")
    sb = ssub.add_parser("backup", help="incremental copy of data/snapshots")
    sb.add_argument("--dest", required=True, type=Path)
    snap.set_defaults(func=cmd_snapshot)

    ext = sub.add_parser("extract", help="Phase 4 field extraction (08)")
    esub = ext.add_subparsers(dest="extract_command", required=True)
    ep = esub.add_parser("plan", help="list what a run would do, without calling the API")
    ep.add_argument("--pages", help="comma-separated page_ids")
    er = esub.add_parser("run", help="extract the planned pages")
    er.add_argument("--pages", help="comma-separated page_ids")
    er.add_argument("--limit", type=int, help="make at most this many calls")
    er.add_argument("--max-usd", type=float, help="a lower cap than the one in config/extraction/extraction.yaml")
    er.add_argument("--retry-failed", action="store_true", help="retry pages held back after repeated call failures")
    esub.add_parser("replay", help="rerun the rule code on stored outputs, without calling the API")
    ev = esub.add_parser("evaluate", help="score the current results against the gold set (09 §5)")
    ev.add_argument("--label", required=True, help="name of this evaluation, such as baseline")
    ev.add_argument("--gold", type=Path, default=GOLD_SET, help="answer file (09 §4, §6); defaults to the gold set")
    es = esub.add_parser("summary", help="statuses and review reasons per page, without values or page text")
    es.add_argument("--pages", help="comma-separated page_ids")
    ext.set_defaults(func=cmd_extract)

    exp = sub.add_parser("export", help="P5 workbook for advisors (10)")
    exp.add_argument("--out", type=Path, help="output .xlsx; default data/exports/advisor_<date>.xlsx")
    exp.add_argument("--on", type=lambda s: date.fromisoformat(s).isoformat(),
                     help="date deadlines are judged expired against (YYYY-MM-DD); default today (UTC)")
    exp.add_argument("--audience", choices=["advisor", "student"], default="advisor",
                     help="advisor: full detail with review reasons; student: the short version (10 §8)")
    exp.set_defaults(func=cmd_export)
    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    if getattr(args, "ready", False) and not args.batch:
        p.error("--ready requires --batch")
    try:
        return args.func(args) or 0
    except (DownloadError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
