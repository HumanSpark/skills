---
name: skill-authoring
description: "How to write a skill that triggers reliably and stays lean: description rules, size, references, success criteria, trigger tests. Use when creating or editing a SKILL.md, or when a skill is not firing when it should."
license: "CC BY 4.0. Credit: Skill Authoring, a free skill from HumanSpark.ai (https://humanspark.ai/skill-authoring/)"
---

# Skill Authoring

A skill is a prompt that loads itself. Its description decides WHETHER it loads; its body decides what
happens once it has. Most failures are in the description.

## 1. Before writing: earn the skill

1. **A problem you hit repeatedly**, not one you can imagine. Build from real material: an incident, a
   runbook, a correction you have had to give twice. A skill built from a generic best-practices article
   teaches the model what it already knows.
2. **One job.** Clear input, clear output, clear edge. Two jobs make two skills.
3. **Check for a neighbour.** Read your skill list. If an existing skill could fire on the same request,
   extend it, or plan a "Not for" line in both descriptions.

## 2. The description (this is what triggers it)

Every installed skill's name and description share one listing in the agent's context, and that listing
has a budget. In Claude Code it is about 1% of the context window; over budget, the descriptions of the
least-used skills are dropped, and a skill without a description cannot trigger on its own. With a few
dozen skills, long descriptions hide each other.

- **About 200 characters, 250 at most.** Add up all your descriptions now and then.
- **Third person, what then when:** "Builds X from Y. Use on "words people type", or when Z."
- **Real trigger words**, the two to four phrases people actually use, not formal task names: "call prep",
  not "generate a discovery call preparation document". Lean slightly pushy: under-triggering is the
  common failure.
- **"Not for X (use Y)"** whenever a neighbour exists. It is the cheapest disambiguation there is.
- **No history, mechanism or rationale.** Those belong in the body.

## 3. The body

- **Only what the model would not know:** your conventions, your tools, your past failures, your
  preferences. Cut generic advice ("write clear code", "test edge cases").
- **Steps for a sequence, with a default.** Number them. Where several approaches are valid, name the one
  to use unless there is a reason not to.
- **Rigidity matches fragility.** Brittle operations (a deploy, a migration, an upload) get exact steps or a
  script. Judgement work (writing, reviewing) gets principles and an example.
- **A concrete example** of input and output where the shape is not obvious. Consistent terms throughout.
- **Success criteria:** a short "Done when" list, so the agent knows when to stop.
- **Under 500 lines and about 5,000 tokens.** Past that, use progressive disclosure: move long reference
  material, templates, worked examples and history into `references/<topic>.md`, and say in SKILL.md
  exactly when to read each one.
- **Scripts** for anything checkable or repeated: they run without being read, so they cost no context.

## 4. Drafting

A SKILL.md is a prompt, so draft it the way you would draft any important prompt (the AI Prompt Creator
skill does this well): give the job, who uses it, what done looks like and the real material. Then cut
the draft against section 3. Draft in one session, test in a fresh one.

## 5. Testing

1. **Without the skill first.** Run two or three representative tasks with no skill and note where the
   model goes wrong. Write the minimum that fixes those gaps; that is the skill.
2. **A `trigger-tests.md` in the skill folder:** three prompts that should load it and two that should not
   (usually a neighbour's request), phrased the way you really ask on an ordinary afternoon. "Test my
   skill" is not a test: the skill will not activate, or the result will not be representative.
3. **After every description change,** run the prompts in a fresh session and check which skill loaded.
4. **When a skill fails to fire, suspect the description first**, then the listing budget, and only then
   the workflow.

## 6. Safety

Bundled scripts run with the agent's permissions. Review every script you add or install: what it reads,
writes, deletes and sends over the network. Keep secrets out of skill folders. Install other people's
skills only from sources you trust, and read them first.

Use the standard vocabulary (skills, references, scripts, progressive disclosure). A home-made acronym
wrapped around the same structure adds friction and no value.

## Done when

- [ ] One job, with a neighbour check done.
- [ ] Description: third person, what and when, real trigger words, "Not for" where needed, 250
      characters or fewer.
- [ ] Body under 500 lines; long material in `references/` with a pointer saying when to read it.
- [ ] Steps with a default path, an example where useful, a "Done when" list.
- [ ] `trigger-tests.md` written and run in a fresh session.
- [ ] Every bundled script reviewed.
