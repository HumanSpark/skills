---
name: private-podcast-episode
description: Turns a written script, briefing or note into an episode on your own private podcast feed - written for the ear, voiced by one or two text-to-speech voices, checked, and published to a password-locked RSS feed you can subscribe to in any podcast app. Use when the user says "make this a private podcast episode", "put this on my private feed", "podcast this", "narrate this", "I want to listen to this", "turn these briefings into episodes", or hands over a script meant to be heard. Also for replacing an episode already on the feed.
license: "CC BY 4.0. Credit: Private Podcast Episode, a free skill from HumanSpark.ai (https://humanspark.ai/private-podcast-episode/)"
---

# Private podcast episode

A private podcast is the easiest way to listen to your own material: briefings, notes, reports, course
scripts. You write it, a text-to-speech (TTS) engine voices it, and it lands in the podcast app you
already use, next to everything else you listen to. Nobody else can see the feed.

There are four steps: write for the ear, mark up the voices, render, publish. Each has a check, and the
checks matter more than the tools.

## 1. Write for the ear

A listener cannot re-read, skim back or glance at a heading. Every sentence is heard once, in order,
often while driving or walking. Write for that.

**Keep the load low**
- **One idea per sentence.** A sentence carrying a clause, a caveat and a list becomes three sentences.
- **Count, then list.** Say how many before starting ("three things") and mark each one ("First",
  "Second"). Keep a spoken list to about five items.
- **Few numbers, one per sentence.** Round where precision does not change the decision. Say what a
  number means ("four of the seven, so most of the room") instead of stacking figures.
- **Never make the listener hold something.** No "as we'll see later", no "the former and the latter",
  no "see above". Restate the thing instead of pointing at it.
- **Signpost.** Open each section with what it covers. Close a long one with its takeaway.

**Keep it plain spoken**
- Write it the way you would say it across a table: everyday words, active voice, contractions.
- No page-only devices: parentheses, slashes, semicolons, "e.g.", "i.e.", "respectively", symbols. Say
  the words.
- Dates and times as they are said ("Monday the twenty-eighth", "half past eight").

**Explain anything obscure, the first time in every episode**
- **Each episode stands alone.** The listener may start anywhere. Re-introduce people by role and
  re-explain terms on first mention in every episode, even when an earlier one already did.
- **Acronyms:** say the full name and what it is, once. After that the short form is fine.
- **Products and companies:** one clause saying what it is ("Notion, a note-taking app").
- **Your own jargon:** expand it or replace it with the plain description.
- **The test:** would a smart listener who was not in the room understand this on first hearing, with
  no screen? If not, explain it or cut it.

For a script someone else wrote, fix what would lose a listener (unexplained acronyms, walls of
figures) and leave their prose alone otherwise. Ask before changing more.

## 2. Mark up the voices

One voice is fine for a short note. For anything over about ten minutes, two voices keep attention far
better, as long as each has a job:

- **The guide** holds the thread. It carries the content, in order, and does most of the talking.
- **The challenger** asks what the listener is thinking. "Hang on, why would anyone do that?" "What does
  that cost?" "Isn't that the same as last week's point?" It pushes back, asks for the example, and
  summarises when a section has run long.

Rules for the challenger:
- Short lines. A question or a push-back, rarely more than two sentences.
- Real questions, never filler. No "Great question", no "Absolutely", no repeating the guide's line back.
- The guide answers every challenge. An unanswered question is worse than none.

Mark each turn with a speaker label at the start of its paragraph, in whatever form your TTS engine
expects. A neutral form that is easy to convert:

```
GUIDE: Three things changed this week. First, the pricing.
CHALLENGER: Which pricing? There were two announcements.
GUIDE: The one for teams. It went from ...
```

Put the title in a frontmatter block at the top, and keep any instructions to yourself out of the
narrated text. Most engines read everything they are given, including comments.

## 3. Render

Use any TTS engine that can do two distinct voices: a hosted API or a local model. Split the script by
speaker label, render each turn with its voice, then join the turns into one file with a short pause
between speakers.

- **Budget the time.** Rendering often takes about as long as the audio itself, and longer on local
  hardware. Run it in the background and render one episode at a time.
- **Name the episode now and keep the name**, for example `weekly-03-pricing-2026-12`. A replacement
  months later needs the same id and the same source file, so keep the source.

## 4. Check, then publish

Run these checks before anything goes on the feed. Each one catches a fault that is embarrassing to
hear and slow to fix.

1. **Loudness between -18 and -15 LUFS** (integrated). Podcast apps do not level episodes for you, so
   a quiet episode stays quiet. Measure it:
   ```
   ffmpeg -i episode.mp3 -af ebur128=framelog=quiet -f null -
   ```
   The "I:" line in the summary is the integrated loudness.
2. **The audio runs to the end of the script.** If your engine writes captions, the last caption
   should end within about three seconds of the end of the file. A bigger gap means a cut-off or
   trailing silence.
3. **No instructions narrated.** Listen to the first minute. A stage direction read aloud ruins it.
4. **The source has not changed since the render.** Compare a hash of the script with the one you
   rendered from.

### The private feed

The feed is a standard RSS file (`feed.xml`) with one `<item>` per episode, served from your own web
server or storage. Two parts, locked differently:

- **`feed.xml` is password protected** with HTTP basic authentication. Most podcast apps, including
  Apple Podcasts and Overcast, accept a feed URL with a username and password. Slow down repeated wrong
  guesses, for example with your web server's rate limiting.
- **The audio files are NOT password protected.** Many podcast apps download episode files without
  sending credentials, so a locked audio file simply fails. Protect them by name instead: give each one
  a random, unguessable name of at least 128 bits.
  ```
  python3 -c "import secrets; print(secrets.token_hex(16))"
  ```
  The only place that name appears is inside the locked feed. Never share or log an audio URL, and keep
  the file that maps episode ids to audio names out of any public repository.

A minimal item:

```xml
<item>
  <title>Weekly briefing 3: the new pricing</title>
  <guid isPermaLink="false">weekly-03-pricing-2026-12</guid>
  <pubDate>Mon, 07 Dec 2026 08:00:00 +0000</pubDate>
  <enclosure url="https://example.com/audio/RANDOM-NAME.mp3" length="BYTES" type="audio/mpeg"/>
  <itunes:duration>1462</itunes:duration>
</item>
```

- Apps list episodes newest first by `pubDate`. If a set must be heard in order, space the dates so
  the first episode is oldest.
- Replacing an episode keeps the same `guid` and points at a new audio file with a new random name.
- Decide how long episodes stay. Briefings go stale in days, so prune old items and files on a schedule.

## Report

Episode title, length, loudness, and that it is in the served feed. Keep it short.

## Costs to state up front

- **Every change after publishing is a re-render.** Bundle fixes into one pass rather than re-rendering
  for each.
- A wrong count or a minor slip in a private episode is rarely worth a re-render. A wrong fact or a
  narrated instruction is.
