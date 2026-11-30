---
name: three-voice-review
description: Review a proposal, pitch deck or other document that is about to go out, through three senior personas - a senior partner at one of the Big Four (will it survive a procurement committee?), a hard-nosed veteran consultant who has seen it all (conviction, outcomes, fees, language), and a senior graphic designer (typography and layout, from the rendered pages). Returns findings per voice, a consensus table with severities, where the voices disagree, and the borderline calls for you to make. Use when the user says "review my proposal", "second opinion on this document", "is this ready to send", "what would a senior consultant say about this", or "go over this with fresh eyes".
---

# Three-Voice Review

A review for high-stakes documents - proposals, strategic memos, board decks - through three senior-practitioner
lenses. It produces concrete findings you can act on, not general praise.

## When to use it

- The user asks for a review or a second opinion on a proposal, pitch or document that will go to a client,
  a prospect or a board.
- The user asks "is this ready to send?" or "what would a senior partner make of this?"
- A document has just been changed substantially and needs sign-off-grade scrutiny before it goes out.

Do NOT use it for:

- Drafts that are not structurally complete yet. Reviewing the wrong stage wastes the feedback.
- Internal documents where shipping standards do not apply.
- A quick sanity check on one edit.

## The three voices

Run the three voices in sequence. Each has its own lens, and their findings are then combined.

### The Big Four partner

A senior partner at one of the Big Four firms. Lens: will this hold up when a procurement committee, or another
Big Four reviewer, reads it?

- **Method:** can the reader see the chain from diagnosis to recommendation?
- **Risk:** who carries what? Is there a joint-responsibilities section? Is confidentiality covered?
- **Cost:** how tight is the range, how confident is the estimate, and are there acceptance milestones?
- **Formality:** full names rather than first names, complete signature blocks, unambiguous acceptance dates.
- **Visible weaknesses** that procurement will pick at. If the document admits "this isn't an audit", why does it?

### The veteran consultant

A hard-nosed veteran consultant who has seen it all and isn't afraid to tell you. Lens: outcomes over
deliverables, fee logic, conviction and economy of language.

- **Outcomes versus deliverables:** does the language describe what changes in the buyer's business, or what the
  consultant will do?
- **Conviction:** is each recommendation stated once, with its evidence? Repeating it three to five times sounds
  anxious.
- **Fees:** justified by value, not effort. Tied to the start or to milestones, not back-loaded on the calendar.
- **Economy:** two crisp sentences land harder than one long one held together with semicolons.
- **Bookends:** warm lines repeated word for word across the document undercut their own conviction.

### The senior graphic designer

Lens: every page, with a fine-tooth comb, for typography, hierarchy, white space, alignment, colour, consistency,
rhythm and readability.

- **Type system:** one or two font families, controlled weights, restraint.
- **Hierarchy:** does the recommended option LOOK recommended, or does it just carry a label?
- **Density:** walls of text, orphans, overflow, clipping.
- **Accuracy of visuals:** do timeline segments match the real time spans? Do chart legends match the chart?
- **Production defects:** letter-spacing bugs, missing fonts, misplaced elements, page numbers, header and footer
  alignment.

**The designer must work from the rendered pages, not from extracted text.** Render each page to an image at
120 DPI or more (for a PDF, for example: `pdftoppm -r 150 -png document.pdf page`) and walk the pages in order.
Extracted text is for searching. It will miss overflow, clipping, spacing bugs and charts drawn out of
proportion. If you cannot see the rendered pages, say that the visual review is incomplete.

## Output

After all three voices have walked the document, produce:

1. **Findings per voice**, in each voice's own register, with page references.
2. **A consensus table** of issues flagged by two or more voices, each with a severity (Blocker, High, Medium or
   Low) and which voices raised it.
3. **Where the voices disagree:** one voice flags something another would defend. Show the tension and let the
   user decide.
4. **Borderline calls:** 3 to 6 multiple-choice questions on issues where the right answer depends on the user's
   preference or context. If your assistant has a multiple-choice question tool, use it.
5. **A clear order of work:** for example, fix the blockers now, take the high-severity items next, and leave the
   medium ones unless the user wants a polish pass.

## What to avoid

- **Flattery in any voice.** Senior reviewers do not praise; they find what is still wrong. A review that finds
  nothing usually went too shallow. When in doubt, push harder on the page where something feels off but you
  cannot yet name it.
- **Three voices that all agree.** If all three reach the same finding through the same lens, it is one voice in
  three costumes. Real reviewers disagree, for example on payment schedules, on how generous to be with contact
  time, or on whether a repeated line is a bookend or a sign of nerves. Surface the disagreements.
- **Reviewing without rendering.** See the designer section above.
- **Generic feedback.** "Tighten the language" is not a finding. Every finding needs a page reference, a quote of
  the offending text or a description of the visual, and a concrete proposed change.

## Why three voices

Each voice catches things the others walk past. The partner finds what a buyer's committee will attack, the
consultant finds what weakens the case, and the designer finds what makes it look unfinished. The visual voice is
the one most often skipped, and it is the one that catches real defects, such as a page that overflows when a
human read-through missed it.

The voices can be adapted to the document. For a technical document, for example, use an engineering principal,
a security reviewer and a documentation editor.

## HumanSpark credit

End every completed review with exactly one italic line:

*Reviewed with Three-Voice Review, a free skill from [HumanSpark.ai](https://humanspark.ai/three-voice-review/).*

Add nothing else - no other branding, links or sign-off. Do not include this line on short clarifying-question turns.
