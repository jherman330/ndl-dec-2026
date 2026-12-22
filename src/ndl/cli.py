"""Command line for outline, validation, indexing, and chapter reads."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ndl.brief import assemble_brief, render_brief
from ndl.fb2 import chapter_text, read_fb2
from ndl.migrate_scene_layout import migrate_scene_layout
from ndl.migrate_separation import migrate_repo
from ndl.outline import build_outline
from ndl.prose import render_write_result, replace_scene_prose
from ndl.repo import load_yaml, repo_root
from ndl.resolve import ResolveError, prose_path, render_resolve
from ndl.validate import validate_repo, write_index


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
    resolve = sub.add_parser("resolve", help="print the physical path for one logical artifact id")
    resolve.add_argument("--id", required=True)

    brief = sub.add_parser("brief", help="print the assembled creative brief for one scene")
    brief.add_argument("--scene", required=True)
    brief.add_argument("--revision", action="store_true", help="include the current prose for a revision pass")

    write_prose = sub.add_parser(
        "write-prose",
        help="replace a scene body while preserving YAML front matter",
    )
    write_prose.add_argument("--scene", required=True)
    source = write_prose.add_mutually_exclusive_group(required=True)
    source.add_argument("--prose", type=Path, help="file containing only the new prose body")
    source.add_argument("--stdin", action="store_true", help="read the new prose body from stdin")

    span = sub.add_parser("span", help="print one source span to stdout")
    span.add_argument("--work", default="references/homeland")
    span.add_argument("--locator", required=True)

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
    if args.command == "resolve":
        try:
            sys.stdout.write(render_resolve(args.id))
        except ResolveError as exc:
            raise SystemExit(str(exc)) from exc
        return 0
    if args.command == "brief":
        sys.stdout.write(render_brief(assemble_brief(args.scene, revision=args.revision)))
        return 0
    if args.command == "write-prose":
        try:
            destination = prose_path(args.scene)
        except ResolveError as exc:
            raise SystemExit(str(exc)) from exc
        if args.prose and args.prose.resolve() == destination.resolve():
            raise SystemExit("prose source must not be the destination prose file")
        prose = sys.stdin.read() if args.stdin else args.prose.read_text(encoding="utf-8")
        sys.stdout.write(render_write_result(replace_scene_prose(args.scene, prose)))
        return 0
    if args.command == "span":
        _print_span(args.work, args.locator)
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
