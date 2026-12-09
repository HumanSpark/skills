---
name: review-pack
description: Builds a review pack - one file holding a detailed report on current status and what's next - the Markdown report alone when there is nothing else to include, or a zip under 4 MB of the report plus screenshots, never a video file - and hands it over as a download the reader can open where they are reading, never as a path on your machine. Use when the user says "review pack", "give me a review pack", "pack it up for me", "a zip to download", "send me the report and screenshots", "all-in-one zip", or asks for something to download and read about finished or in-flight work. Also use when a brief says to deliver a review pack at the end.
license: "CC BY 4.0. Credit: Review Pack, a free skill from HumanSpark.ai (https://humanspark.ai/review-pack/)"
---

# Review pack

A review pack is how you hand finished or in-flight work to someone who will sit down and judge it,
often on a phone or in a browser, away from your machine. It is one file they can download and open:
a detailed report, on its own or zipped with the screenshots it talks about.

Two failures are common. The pack grows too big to download comfortably, because recordings and full
logs went in. Or the "report" is a list of files with no account of what changed. These rules prevent
both.

## The five rules

1. **One file.** Nothing to include beside the report: the Markdown report alone, no zip. Screenshots or
   other files: one zip under 4 MB. Measure the finished zip, never estimate: under 4,000,000 bytes. Aim
   for about 3 MB, so one late screenshot does not tip it over.
2. **Never a video file.** No `.mp4`, `.webm`, `.mov`, `.mkv`, `.avi` or animated `.gif`. If motion
   matters, show it as two or three still frames, each with a caption: before, during, after. A
   recording can live somewhere else; say where in the report.
3. **Screenshots wherever there is something to see.** A page, a terminal result, a rendered document.
   Matching before and after pairs when the work changed something that already existed. Use made-up
   example data unless the reader asked for real data.
4. **Hand it over as a download where they read.** Attach the pack in the chat, the ticket or the
   email the reader actually uses, and check that the attachment went through. A path on your machine,
   or "it's in the output folder", is not delivery: they may be reading on a phone and cannot open it.
   You can mention the path as well, never instead. If the attachment fails, say so plainly and fix it.
5. **Always the report.** In a zip it is `REPORT.md` at the top level. Detailed, on current status and
   what's next. Typically 2,000 to 3,000 words, up to 10,000 when the work needs it. A file index is
   never a report.

## The report

The report is the thing they sit down with, read with the screenshots open. Use the room for the detail
of each change, not for narration.

- **Lead with status.** The first screen says what is done or live, the version or commit, the test
  result, and what is waiting on the reader.
- **A "Where to look in this pack" table** near the top: each path and what it is.
- **For each change, before and after in words.** "Before: ... Now: ..." The reader should not have to
  compare two images to learn what moved.
- **Every change names the screenshot that shows it**, by its path in the pack. A change with no
  picture says why there is none.
- **Evidence as measured values.** The check you ran and the numbers it gave, not "tests pass".
- **What is not claimed.** Anything you did not verify, said plainly.
- **What's next, and what is theirs.** Decisions only the reader can make, each with what it blocks.
- Make it easy to read once: a heading every few paragraphs, one idea per sentence, numbered steps for
  anything in sequence, the real figure before the principle.

## What goes in, and what stays out

| In | Out |
|---|---|
| `REPORT.md` | video of any kind |
| `screenshots/` (PNG or JPEG, each under 2000 px on both sides) | full test or build logs (quote the verdict and the counts in the report; say where the log is) |
| small documents the report cites (a plan, a decision record) | databases, backups, archives inside the archive |
| raw measurements as a small JSON or CSV | anything with a password, token, key or real customer data |
| a self-contained HTML review page, if one was built and it fits | the same thing in two formats |

If screenshots push it over 4 MB: convert the largest PNGs to JPEG at quality 80 or resize them, then
drop the least important. Never drop the report, and never ship it over the limit with an apology.

## Build it

**Report only:** name it `<project>-<topic>-review-YYYYMMDD-HHMMSS.md`, check it is 500 to 10,000 words
and holds nothing that looks like a key or token, then hand it over as in "Then" below.

**With screenshots or other files:** build the zip. If this skill came with `scripts/build_pack.py`,
use it. It needs Python 3 and nothing else.

```
python3 scripts/build_pack.py <folder> <out.zip>
```

Add `--dry-run` to run every check without writing anything. It refuses, with the reason and a non-zero
exit, when:

- there is no `REPORT.md` at the top of the folder
- the report is under 500 words (a stub) or over 10,000
- any video file is present
- a credential-shaped string appears in a text file
- the output name already exists
- the finished zip is 4 MB or more (it deletes it)

On success it prints the size, the file and screenshot counts and the report's word count. Quote those
numbers when you hand the pack over: they are the evidence.

If you only have this file and not the script, run the same checks yourself before zipping: count the
report's words, list the files and look for video extensions, search the text files for anything that
looks like a key or token, then measure the finished zip in bytes.

## Then

1. **Name it uniquely**: `<project>-<topic>-review-pack-YYYYMMDD-HHMMSS.zip`. Never overwrite an earlier
   pack.
2. **Keep a copy somewhere durable**, not a temporary folder that gets cleared.
3. **Attach it where the reader reads**, and confirm it arrived (rule 4).
4. **Say in one or two lines**: that it is attached, its size, what to open first (`REPORT.md`), and
   anything left out and where it is.

## Do not

- Ship a pack with no screenshot when the work had anything to look at. Say why if there truly is none.
- Let a README or a file table stand in for the report.
- Include a video "because it is small". The rule is never.
- Estimate the size. Measure the finished zip.
- Zip a report that has nothing beside it. A lone Markdown file is the pack.
- Give a path or a link in place of the attached file.
- Wait to be asked twice. When someone says "review pack", this is what they get the first time.
