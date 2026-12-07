#!/usr/bin/env python3
# File: scripts/build_pack.py
# Purpose: Build a review pack zip from a folder, and refuse one that breaks the rules (size, no video, a real report).
# Project: Review Pack skill (HumanSpark.ai, CC BY 4.0) | Date: 2026-12-07
#
# Overview: a review pack is ONE zip under 4 MB with a detailed REPORT.md and screenshots, and never a video
# file. This script turns those rules into a check. It reads the folder and refuses (exit 1, the reason and a
# hint on stderr) when REPORT.md is missing at the top level, is a stub or is over the word limit, when any video
# file is present, when a credential-shaped string appears in a text file, or when the output name already
# exists. Then it writes the zip, tests it, and refuses and DELETES it if it is 4 MB or more. On success it
# prints the measured size, the counts and the report's word count. Standard library only.
from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path

LIMIT_BYTES = 4_000_000
REPORT = "REPORT.md"
MIN_WORDS, MAX_WORDS = 500, 10_000
VIDEO = {".mp4", ".webm", ".mov", ".mkv", ".avi", ".m4v", ".gif"}
IMAGES = {".png", ".jpg", ".jpeg", ".webp"}
# Common token shapes: bearer tokens, sk- style API keys, GitHub tokens, AWS access keys, private key blocks.
CREDENTIAL = re.compile(
    rb"Bearer [A-Za-z0-9_\-]{20,}|sk-[A-Za-z0-9_\-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}"
    rb"|-----BEGIN [A-Z ]*PRIVATE KEY-----"
)


def refuse(what: str, hint: str) -> int:
    print(f"refused: {what}\nhint: {hint}", file=sys.stderr)
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a review pack zip (under 4 MB, REPORT.md, screenshots, no video).",
        epilog="example: build_pack.py ./pack ./myproject-launch-review-pack-20261207-101500.zip",
    )
    parser.add_argument("folder", type=Path, help="the folder to pack; REPORT.md must be at its top level")
    parser.add_argument("out", type=Path, help="the zip to write; must not exist")
    parser.add_argument("--dry-run", action="store_true", help="run every check and report the size, write nothing")
    args = parser.parse_args()
    if not args.folder.is_dir():
        return refuse(f"{args.folder} is not a folder", "give the folder that holds REPORT.md")
    files = sorted(f for f in args.folder.rglob("*") if f.is_file())
    report = args.folder / REPORT
    if not report.is_file():
        return refuse(f"no {REPORT} at the top of {args.folder}", "write the detailed report first; a file index is not a report")
    words = len(report.read_text(encoding="utf-8").split())
    if words < MIN_WORDS:
        return refuse(f"{REPORT} is {words} words", f"a review pack's report is detailed: typically 2,000 to 3,000 words, at least {MIN_WORDS}")
    if words > MAX_WORDS:
        return refuse(f"{REPORT} is {words} words", f"the limit is {MAX_WORDS:,}; move detail into a supporting file the report cites")
    videos = [str(f.relative_to(args.folder)) for f in files if f.suffix.lower() in VIDEO]
    if videos:
        return refuse(f"video files present: {', '.join(videos)}", "never video in a review pack: use two or three captioned still frames instead")
    leaks = [str(f.relative_to(args.folder)) for f in files if f.suffix.lower() not in IMAGES and CREDENTIAL.search(f.read_bytes())]
    if leaks:
        return refuse(f"credential-shaped text in: {', '.join(leaks)}", "remove or redact it; test logs often print tokens")
    if args.out.exists():
        return refuse(f"{args.out} already exists", "name each pack uniquely (add the time); never overwrite an earlier one")
    shots = sum(f.suffix.lower() in IMAGES for f in files)
    if args.dry_run:
        raw = sum(f.stat().st_size for f in files)
        print(f"dry run: {len(files)} files, {shots} screenshots, report {words:,} words, {raw:,} bytes before compression")
        return 0
    with zipfile.ZipFile(args.out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in files:
            z.write(f, f.relative_to(args.folder))
    with zipfile.ZipFile(args.out) as z:
        bad = z.testzip()
    size = args.out.stat().st_size
    if bad is not None or size >= LIMIT_BYTES:
        args.out.unlink()
        if bad is not None:
            return refuse(f"the zip failed its own test at {bad}", "rebuild it")
        return refuse(
            f"the zip is {size:,} bytes ({size / 1e6:.2f} MB), not under 4 MB; it was deleted",
            "convert the largest PNGs to JPEG or resize them, then drop the least important file; never the report",
        )
    note = "" if shots else " | NO screenshots: say why in the report"
    print(f"{args.out} | {size:,} bytes ({size / 1e6:.2f} MB, under 4 MB) | {len(files)} files, {shots} screenshots | report {words:,} words{note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
