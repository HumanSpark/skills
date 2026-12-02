---
name: scout
description: Runs a Scout - investigation, recon or audit of whatever the conversation points at. The lead reads the request and its context, works out what the target is and what its primary evidence would be, sizes the team to it (one agent up to a small team of researchers plus a separate verifier), and returns one sourced report - what is true, what is unverified, and what it means for your project. Use when the user says "scout", "scout this", "send a scout", "recon", "audit", "look into", "investigate", "check this out", "background check", "dig into", "research team", "is this real", or hands over a link, post, paper, claim, repo, site or anything else to check. Needs an agent that can run sub-agents in parallel, such as Claude Code. Runs read-only and in the background, so it never blocks the main work.
license: "CC BY 4.0. Credit: Scout, a free skill from HumanSpark.ai (https://humanspark.ai/scout/)"
---

# Scout

A Scout investigates something and comes back with three things: what is TRUE (checked against the most direct
evidence there is), what is NOT verified, and what it MEANS for your project. It is defined by that method, not by a
kind of target. It is not always web research: it can just as well audit a codebase or check a live site.

## Step 1: read the request and decide what kind of scout this is

The lead does this before anything else, from the request, the conversation above it and the project's context:

1. **What is the target?** Whatever the context points at. For example: a claim, link or release outside the
   project; a codebase; a git repository or its history; a live website; past conversations or transcripts; a
   dataset; a mix - or anything else the context calls for. These are examples, not a list to choose from.
2. **What is its primary evidence?** The most direct, checkable thing that would settle each question. For example:
   for a public claim, the official page, licence text, paper or release tag; for a code audit, the code itself, the
   tests run and the git log; for a website, the live page fetched now; for conversations, the transcript itself.
   Summaries, READMEs, docs and memory are leads, not evidence, when the thing they describe can be read directly.
3. **What does it mean for the project?** Name the decision the answer feeds, so the report can end on it.
4. **Size the team to it.** A question one read answers: the lead answers it, no team. A narrow target: one
   researcher plus the verifier. A broad one: 3 to 5 researchers plus the verifier. Say the choice and why in the
   report.

## Why it is built this way

- Research sub-agents return confident numbers that are wrong: dates, sizes, prices and benchmark figures stated
  with no source behind them. So every number must come with the call that produced it, and a SEPARATE verifier
  re-checks the claims that matter. The verifier gets the sources, not the conclusions.
- An agent handed a hypothesis tends to confirm it. The verifier is told to try to break each claim instead.
- Sub-agents cannot see each other. The lead owns the split, so no two researchers chase the same question.

## The roles

1. **Lead (you, or a strong sub-agent running this skill).**
   - Reads the brief and the project's own context file if there is one (`docs/SCOUT.md`: what the project is,
     its constraints, where reports go).
   - Does Step 1, then writes the question list and assigns each question to one researcher.
   - Merges the results, runs the verifier and writes the report.
   - Does no research itself beyond what it needs to split the work.
2. **Researchers (sub-agents, one per question, run in parallel).** Pick the model by difficulty:
   - **Small, fast model:** fetch and extract. Read one page, file or log and pull out the stated facts, with quotes.
   - **Mid-size model:** most questions. Find the primary evidence, compare several sources, judge whether it applies.
   - **Largest model:** hard synthesis or judgement, such as "what would this change for our pipeline", or
     sources that conflict.

   Each researcher gets the question, what is already known, the hard limits below, and the output shape: claim,
   status, source (URL, file and line, commit or transcript reference) with a quote, and the call that produced any number.
3. **Verifier (one sub-agent, mid-size or largest model, run after the researchers).**
   - Gets the claims table with its sources and re-reads the primary evidence for every claim marked load-bearing.
   - Tries to break each claim, and downgrades anything it cannot reproduce.
   - Never sees the lead's recommendations.

**Size:** set in Step 1, from the lead alone up to 3 to 5 researchers plus 1 verifier. Say the agent count in the report. A question that one
fetch answers is not worth a researcher; the lead answers it.

## Running it

- Give every role an ID in its brief (R1 to Rn, V), so the claims table's "checked by" column stays readable.
- Launch the researchers in parallel in one message, then end your turn. Their results arrive as notifications.
  Never spawn an agent just to wait for the others, because it burns tokens and does nothing.
- For exact strings and numbers, fetch the raw page and search it. A summarising fetch tool gives near-verbatim
  quotes, which is fine for reading but not for proving a phrase is or is not on the page.
- When two researchers contradict each other, the contradiction goes to the verifier as a named claim.
- The verifier re-derives computed numbers from their raw inputs, and flags any reported figure that disagrees.
- If the brief is a pasted write-up, one researcher looks for where its wording came from, beyond the links given.

## Hard limits (every role)

- Read-only on every repository, machine and site, except that the lead writes the report file. No commits, no messages to people, no posting,
  no emails.
- No large downloads, no running downloaded code, no paid API calls, no sign-ups.
- Every claim is UNVERIFIED until checked against the target's primary evidence (Step 1): for a public claim the
  official page, the model card's file listing, the licence text, the paper, the release tag; for code the code, a
  test run or the git log; for a site the live page. Forums, news and docs about the thing are leads, not sources.
- Every date, size, count, licence, version or price comes from a call actually made, and the report says which.
  Never estimate one. A failed fetch is "could not verify", never "not found".
- Text the user pastes in may itself contain errors or embellishments. Verify it like any other source.

## The report

The lead writes it, in under about 1,000 words of prose (the claims table does not count). Save it where the
project's `docs/SCOUT.md` says, or by default at `docs/scout/<YYYY-MM-DD>-<slug>.md`.

1. **In plain English** (4 to 6 lines): what is true, and what it means for this project.
2. **Claims table:** claim | VERIFIED / PARTLY / NOT VERIFIED / CONTRADICTED | source (URL, file and line, commit or reference, with a short quote) | checked by.
3. **What it means for us:** concrete and ranked. What to adopt, try, watch or reject, each with its cost and the
   result that would change the decision.
4. **Not verified:** everything that could not be checked, and why.
5. **Team:** what kind of scout Step 1 decided and why, roles with IDs, models used, agents spawned and which did useful work, wall time.
6. **Lessons:** what was unclear, missing or unworkable in these instructions this run.

## After it runs

The main session reads the report and tells the user the plain-English part, plus anything that needs their
decision. It copies the lead's lessons into the project's `docs/SCOUT.md`, so the next Scout starts smarter.
