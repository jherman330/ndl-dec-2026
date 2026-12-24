"""Command line for outline, validation, indexing, and chapter reads."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

from ndl.approve import ApprovalError, approve, reject
from ndl.enrich import EnrichmentError, decide_enrichment
from ndl.supersede import SupersedeError, apply_supersede, preview_supersede
from ndl.brief import assemble_brief, render_brief, render_inspection
from ndl.fb2 import chapter_text, read_fb2
from ndl.inventory import build_inventory, render_inventory
from ndl.observe import ObservationError, assemble_observe_brief, render_observe_brief, store_observation
from ndl.migrate_scene_layout import migrate_scene_layout
from ndl.migrate_separation import migrate_repo
from ndl.outline import build_outline
from ndl.overlay import DEFAULT_GAP_THRESHOLD, write_overlay
from ndl.prose import (
    ProseError,
    list_prose_revisions,
    migrate_prose_layout,
    promote_prose_revision,
    render_promote_result,
    render_revision_list,
    render_write_result,
    replace_scene_prose,
    write_prose_candidate,
)
from ndl.repo import load_yaml, repo_root
from ndl.resolve import ResolveError, prose_path, render_resolve
from ndl.selection import SelectionError, store_selection
from ndl.validate import validate_repo, write_index
from ndl.worldstate import render_worldstate, resolve_state


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ndl")
    sub = parser.add_subparsers(dest="command", required=True)

    outline = sub.add_parser("outline", help="write the chapter index without prose")
    outline.add_argument("--work", default="references/homeland")
    outline.add_argument("--fb2", type=Path)

    sub.add_parser("validate", help="check schemas, ids, and references")
    sub.add_parser("index", help="rebuild index/catalog.yaml")
    sub.add_parser("migrate-separation", help="migrate scenes, beats, and spines to the separated contract")
    layout = sub.add_parser("migrate-scene-layout", help="move Anvernish Book One scenes into scene directories")
    layout.add_argument("--dry-run", action="store_true")
    prose_layout = sub.add_parser(
        "migrate-prose-layout",
        help="move scene-centric prose into prose/prose.md and prose/revisions/",
    )
    prose_layout.add_argument("--dry-run", action="store_true")
    resolve = sub.add_parser("resolve", help="print the physical path for one logical artifact id")
    resolve.add_argument("--id", required=True)

    brief = sub.add_parser("brief", help="print the assembled creative brief for one scene")
    brief.add_argument("--scene", required=True)
    brief.add_argument("--revision", action="store_true", help="include the current prose for a revision pass")
    brief.add_argument(
        "--inspect",
        action="store_true",
        help="print engineering inspection data instead of the creative prompt",
    )

    inventory = sub.add_parser(
        "context-inventory",
        help="print the deterministic fictional-knowledge inventory for semantic selection",
    )
    inventory.add_argument("--scene", required=True)
    inventory.add_argument(
        "--include",
        action="append",
        default=[],
        help="load an additional catalog biography for this inventory pass",
    )

    select = sub.add_parser(
        "context-select",
        help="validate and store a derived context selection record",
    )
    select.add_argument("--scene", required=True)
    select.add_argument("--selection", type=Path, required=True, help="YAML selection and projection record")

    worldstate = sub.add_parser(
        "worldstate",
        help="inspect resolved worldstate at a scene position",
    )
    worldstate.add_argument("--scene", required=True)
    worldstate.add_argument("--when", choices=("before", "after"), default="before")
    worldstate.add_argument("--entity", help="optional subject id filter")
    worldstate.add_argument(
        "--include-draft",
        action="store_true",
        help="include unapproved draft state for inspection; not authoritative",
    )

    observe_brief = sub.add_parser(
        "observe-brief",
        help="print the deterministic Narrative Observer brief for one scene",
    )
    observe_brief.add_argument("--scene", required=True)
    observe_brief.add_argument(
        "--include-draft",
        action="store_true",
        help="include unapproved draft prior state for development inspection; not authoritative",
    )

    observe_store = sub.add_parser(
        "observe-store",
        help="validate and store a draft narrative observation",
    )
    observe_store.add_argument("--scene", required=True)
    observe_store.add_argument("--observation", type=Path, required=True)
    observe_store.add_argument(
        "--include-draft",
        action="store_true",
        help="validate against explicitly requested draft prior state",
    )

    approve_cmd = sub.add_parser("approve", help="explicitly approve prose, an observation, or initial worldstate")
    approve_cmd.add_argument("--id", required=True)
    approve_cmd.add_argument("--reviewer", required=True)
    approve_cmd.add_argument("--notes")

    reject_cmd = sub.add_parser("reject", help="explicitly reject prose, an observation, or initial worldstate")
    reject_cmd.add_argument("--id", required=True)
    reject_cmd.add_argument("--reviewer", required=True)
    reject_cmd.add_argument("--notes")

    enrich_cmd = sub.add_parser("enrich", help="accept or reject scene-derived enrichment items")
    enrich_cmd.add_argument("--scene", required=True)
    enrich_cmd.add_argument("--accept", action="append", default=[])
    enrich_cmd.add_argument("--reject", action="append", default=[])
    enrich_cmd.add_argument("--reviewer", required=True)

    supersede_cmd = sub.add_parser("supersede", help="preview or supersede one scene or a declared group")
    supersede_cmd.add_argument("--scene")
    supersede_cmd.add_argument("--from", dest="start")
    supersede_cmd.add_argument("--to", dest="end")
    supersede_cmd.add_argument("--preview", action="store_true")
    supersede_cmd.add_argument("--reviewer")

    write_prose = sub.add_parser(
        "write-prose",
        help="replace a scene body while preserving YAML front matter",
    )
    write_prose.add_argument("--scene", required=True)
    source = write_prose.add_mutually_exclusive_group(required=True)
    source.add_argument("--prose", type=Path, help="file containing only the new prose body")
    source.add_argument("--stdin", action="store_true", help="read the new prose body from stdin")
    write_prose.add_argument(
        "--candidate",
        action="store_true",
        help="store a non-canonical editorial candidate under prose/revisions/",
    )

    revisions = sub.add_parser("prose-revisions", help="list canonical prose and editorial revisions for one scene")
    revisions.add_argument("--scene", required=True)

    promote = sub.add_parser(
        "promote-prose",
        help="promote one editorial revision to canonical prose after archiving the current body",
    )
    promote.add_argument("--scene", required=True)
    promote.add_argument("--revision", required=True, help="revision name such as prose-v2")

    span = sub.add_parser("span", help="print one source span to stdout")
    span.add_argument("--work", default="references/homeland")
    span.add_argument("--locator", required=True)

    overlay = sub.add_parser(
        "journey-overlay",
        help="write a read-only book-wide journey overlay from the journey projection",
    )
    overlay.add_argument("--work", default="domain/anvernish/book1/work")
    overlay.add_argument("--out", type=Path, help="write HTML or JSON to this path; otherwise print to stdout")
    overlay.add_argument("--json", action="store_true", help="emit the overlay model as JSON instead of HTML")
    overlay.add_argument(
        "--gap-threshold",
        type=int,
        default=DEFAULT_GAP_THRESHOLD,
        help="plain scene-interval count used to flag possible long gaps",
    )

    args = parser.parse_args(argv)
    if args.command == "outline":
        written = build_outline(args.work, args.fb2)
        for label, path in written.items():
            print(f"{label}: {path.relative_to(repo_root()).as_posix()}")
        return 0
    if args.command == "validate":
        errors = validate_repo()
        if errors:
            for error in errors:
                print(error)
            print(f"{len(errors)} error(s)")
            return 1
        print("valid")
        return 0
    if args.command == "index":
        path = write_index()
        print(path.relative_to(repo_root()).as_posix())
        return 0
    if args.command == "migrate-separation":
        counts = migrate_repo()
        print(counts)
        return 0
    if args.command == "migrate-scene-layout":
        print(migrate_scene_layout(dry_run=args.dry_run))
        return 0
    if args.command == "migrate-prose-layout":
        try:
            print(migrate_prose_layout(dry_run=args.dry_run))
        except ProseError as exc:
            raise SystemExit(str(exc)) from exc
        return 0
    if args.command == "resolve":
        try:
            sys.stdout.write(render_resolve(args.id))
        except ResolveError as exc:
            raise SystemExit(str(exc)) from exc
        return 0
    if args.command == "brief":
        assembled = assemble_brief(args.scene, revision=args.revision)
        if args.inspect:
            sys.stdout.write(render_inspection(assembled))
        else:
            sys.stdout.write(render_brief(assembled))
        return 0
    if args.command == "context-inventory":
        try:
            sys.stdout.write(
                render_inventory(build_inventory(args.scene, root=repo_root(), include=args.include))
            )
        except Exception as exc:
            raise SystemExit(str(exc)) from exc
        return 0
    if args.command == "context-select":
        loaded = load_yaml(args.selection)
        if not isinstance(loaded, dict):
            raise SystemExit("selection file must be a YAML mapping")
        try:
            stored = store_selection(args.scene, loaded)
        except SelectionError as exc:
            raise SystemExit(str(exc)) from exc
        print(stored["path"])
        print(f"input_hash: {stored['input_hash']}")
        print(f"freshness: {stored['freshness']}")
        return 0
    if args.command == "observe-brief":
        try:
            brief = assemble_observe_brief(
                args.scene,
                root=repo_root(),
                include_draft=args.include_draft,
            )
        except Exception as exc:
            raise SystemExit(str(exc)) from exc
        sys.stdout.write(render_observe_brief(brief))
        return 0
    if args.command == "observe-store":
        loaded = load_yaml(args.observation)
        if not isinstance(loaded, dict):
            raise SystemExit("observation file must be a YAML mapping")
        try:
            stored = store_observation(
                args.scene,
                loaded,
                root=repo_root(),
                include_draft=args.include_draft,
            )
        except ObservationError as exc:
            raise SystemExit(str(exc)) from exc
        print(stored["path"])
        print(stored["worldstate_path"])
        print(f"prose_hash: {stored['prose_hash']}")
        print(f"status: {stored['status']}")
        return 0
    if args.command == "approve":
        try:
            stored = approve(args.id, reviewer=args.reviewer, notes=args.notes)
        except ApprovalError as exc:
            raise SystemExit(str(exc)) from exc
        print(stored["path"])
        print(f"decision: {stored['decision']}")
        print(f"kind: {stored['kind']}")
        return 0
    if args.command == "enrich":
        try:
            stored = decide_enrichment(
                args.scene,
                accept=args.accept,
                reject=args.reject,
                reviewer=args.reviewer,
            )
        except EnrichmentError as exc:
            raise SystemExit(str(exc)) from exc
        print(stored["path"])
        print(f"status: {stored['status']}")
        return 0
    if args.command == "supersede":
        try:
            if args.preview:
                report = preview_supersede(scene=args.scene, start=args.start, end=args.end)
            elif not args.reviewer:
                raise SupersedeError("supersession requires --preview or --reviewer")
            else:
                report = apply_supersede(
                    scene=args.scene,
                    start=args.start,
                    end=args.end,
                    reviewer=args.reviewer,
                )
        except SupersedeError as exc:
            raise SystemExit(str(exc)) from exc
        sys.stdout.write(yaml.safe_dump(report, sort_keys=False, allow_unicode=True, width=10000))
        return 0
    if args.command == "reject":
        try:
            stored = reject(args.id, reviewer=args.reviewer, notes=args.notes)
        except ApprovalError as exc:
            raise SystemExit(str(exc)) from exc
        print(stored["path"])
        print(f"decision: {stored['decision']}")
        print(f"kind: {stored['kind']}")
        return 0
    if args.command == "worldstate":
        try:
            resolved = resolve_state(
                args.scene,
                when=args.when,
                entity=args.entity,
                root=repo_root(),
                authoritative_only=not args.include_draft,
            )
        except Exception as exc:
            raise SystemExit(str(exc)) from exc
        sys.stdout.write(render_worldstate(resolved))
        return 0
    if args.command == "write-prose":
        try:
            destination = prose_path(args.scene)
        except ResolveError as exc:
            raise SystemExit(str(exc)) from exc
        if args.prose and args.prose.resolve() == destination.resolve():
            raise SystemExit("prose source must not be the destination prose file")
        prose = sys.stdin.read() if args.stdin else args.prose.read_text(encoding="utf-8")
        try:
            result = (
                write_prose_candidate(args.scene, prose)
                if args.candidate
                else replace_scene_prose(args.scene, prose)
            )
        except (ProseError, ValueError, FileNotFoundError) as exc:
            raise SystemExit(str(exc)) from exc
        sys.stdout.write(render_write_result(result))
        return 0
    if args.command == "prose-revisions":
        try:
            sys.stdout.write(render_revision_list(list_prose_revisions(args.scene)))
        except (ResolveError, FileNotFoundError) as exc:
            raise SystemExit(str(exc)) from exc
        return 0
    if args.command == "promote-prose":
        try:
            sys.stdout.write(render_promote_result(promote_prose_revision(args.scene, args.revision)))
        except (ProseError, ResolveError, FileNotFoundError) as exc:
            raise SystemExit(str(exc)) from exc
        return 0
    if args.command == "span":
        _print_span(args.work, args.locator)
        return 0
    if args.command == "journey-overlay":
        text = write_overlay(
            args.work,
            out=args.out,
            json_output=args.json,
            root=repo_root(),
            gap_threshold=args.gap_threshold,
        )
        if args.out is None:
            sys.stdout.write(text)
        else:
            print(args.out)
        return 0
    return 2


def _print_span(work: str, locator: str) -> None:
    root = repo_root()
    source = load_yaml(root / work / "source.yaml")
    if not isinstance(source, dict) or not source.get("local_path"):
        raise SystemExit("source.yaml has no local_path; run ndl outline")
    fb2_path = root / str(source["local_path"])
    sys.stdout.write(chapter_text(read_fb2(fb2_path), locator))
    sys.stdout.write("\n")


if __name__ == "__main__":
    raise SystemExit(main())
