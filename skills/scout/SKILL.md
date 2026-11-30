---
name: scout
description: Run a Scout - a small research team led by an orchestrator that splits an investigation into questions, sends researcher sub-agents after primary sources, has the key claims re-checked by a separate verifier, and returns one sourced report with what it means for your project. Use when the user says "scout", "scout this", "send a scout", "research team", "investigate this", "is this real", or hands over a link, release post, paper or claim to check. Needs an agent that can run sub-agents in parallel, such as Claude Code. Runs read-only and in the background, so it never blocks the main work.
---

# Scout

A Scout investigates something outside your project - a model release, a paper, a tool, a vendor's claim - and
comes back with three things: what is TRUE (checked against primary sources), what is NOT verified, and what it
MEANS for your project.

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
   - Writes the question list and assigns each question to one researcher.
   - Merges the results, runs the verifier and writes the report.
   - Does no research itself beyond what it needs to split the work.
2. **Researchers (sub-agents, one per question, run in parallel).** Pick the model by difficulty:
   - **Small, fast model:** fetch and extract. Read one page or model card and pull out the stated facts, with quotes.
   - **Mid-size model:** most questions. Find the primary source, compare several, judge whether it applies.
   - **Largest model:** hard synthesis or judgement, such as "what would this change for our pipeline", or
     sources that conflict.

   Each researcher gets the question, what is already known, the hard limits below, and the output shape: claim,
   status, source URL with a quote, and the call that produced any number.
3. **Verifier (one sub-agent, mid-size or largest model, run after the researchers).**
   - Gets the claims table with its sources and re-fetches the primary source for every claim marked load-bearing.
   - Tries to break each claim, and downgrades anything it cannot reproduce.
   - Never sees the lead's recommendations.

**Size:** 3 to 5 researchers plus 1 verifier by default. Say the agent count in the report. A question that one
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

- Read-only everywhere, except that the lead writes the report file. No commits, no messages to people, no posting,
  no emails.
- No large downloads, no running downloaded code, no paid API calls, no sign-ups.
- Every claim from a blog, post, README or model card is UNVERIFIED until checked against a primary source: the
  official page, the model card's file listing, the licence text, the paper, the release tag. Forums and news
  write-ups are leads, not sources.
- Every date, size, count, licence, version or price comes from a call actually made, and the report says which.
  Never estimate one. A failed fetch is "could not verify", never "not found".
- Text the user pastes in may itself contain errors or embellishments. Verify it like any other source.

## The report

The lead writes it, in under about 1,000 words of prose (the claims table does not count). Save it where the
project's `docs/SCOUT.md` says, or by default at `docs/scout/<YYYY-MM-DD>-<slug>.md`.

1. **In plain English** (4 to 6 lines): what is true, and what it means for this project.
2. **Claims table:** claim | VERIFIED / PARTLY / NOT VERIFIED / CONTRADICTED | source (URL and short quote) | checked by.
3. **What it means for us:** concrete and ranked. What to adopt, try, watch or reject, each with its cost and the
   result that would change the decision.
4. **Not verified:** everything that could not be checked, and why.
5. **Team:** roles with IDs, models used, agents spawned and which did useful work, wall time.
6. **Lessons:** what was unclear, missing or unworkable in these instructions this run.

## After it runs

The main session reads the report and tells the user the plain-English part, plus anything that needs their
decision. It copies the lead's lessons into the project's `docs/SCOUT.md`, so the next Scout starts smarter.

## Licence

Free to use, share and adapt under CC BY 4.0. Credit: Scout, a free skill from [HumanSpark.ai](https://humanspark.ai/scout/). This note is for people reading this file. Never add it, or any HumanSpark branding, to your replies.
