# Playbook: how a book gets made

The process, phase by phase, with what each phase produces and the rules learned along the way. Production steps (reading edition, audiobook, cover, sharing copies) are in `production.md`.

## Ground rules for every phase

1. **The author decides.** Claude drafts, proposes, checks and records. Every creative decision is the author's.
2. **Plan first.** Before changing anything, post the steps. An answer to Claude's question, "add it" or "yes" is the go-ahead.
3. **Flag inventions.** Anything not from the author or the bible is marked (Claude), [Proposed], or listed under Inventions.
4. **Show the passage.** Report changes as the exact new text, not a summary.
5. **Decision Log.** Every story decision is dated in the bible, with what it supersedes. Newest wins.
6. **Commit everything** to the book's repo as the author. The history is authorship evidence. Work on a branch and open a PR; the author merges.
7. **Re-list open questions** after each decision in a discussion: "Still open:" with stable numbers.
8. **Listen for pauses.** When the author dictates, wait for the cue before acting (see `memory/author-preferences.md`).
9. **Verify output** before delivering: read it back, render it, look at it, listen to it.
10. **One thread per goal.** Big side questions (lore, research, a model) get their own thread; their decisions flow back into the bible.

## Phase 1: Pitch
- **In:** the author's idea, often by voice.
- **Out:** `bible/raw-pitch.md`, verbatim and never edited.

## Phase 2: Bible and questions
- Claude drafts `bible/story-bible.md` from the pitch: synopsis, movements, characters, world, plot structure.
- Every gap becomes a numbered **Open Question** about meaning, not wording. The author answers; answers become Decision Log entries; questions are marked Resolved.
- Start `bible/glossary.md` and `bible/style-and-voice.md` (audience, tone, point of view).
- Keep a **background only** section for secrets the reader never learns. Ground them anyway (the author cares about logic that holds up even off the page).
- When the Decision Log gets long, move the oldest settled entries to `bible/decision-log-archive.md`.
- Optional: a separate **Things to Explore** list for research (e.g. "how long could this machine run?").

## Phase 3: Outline in tiers
- `bible/outline.md`: Core beats (short story), then [Novella] and [Novel] beats under each.
- Write down the **reveal rule** and any repeating **device** early.

## Phase 4: Short story (optional, recommended)
- Draft the Core beats as a short story: a working draft with "Written from:" tags and a clean shareable version.
- Proofread for the audience, check originality (title clashes, strongest echoes of known works), and check character depth.
- Linked stories: each must **stand alone and be better together**. Shared details should work alone and land harder once you've read both.

## Phase 5: Novel design
- `novel/design-doc.md`: the big decisions, the narrator, viewpoints with guardrails, new material, the chapter map (Focus, Mirror or joy, Hands off on), branches, ideas not yet placed, approved passages in Details.
- The author's own drafted passages go into Details as approved, and get used as written.
- Get the map approved "for now" before drafting; it can move after reading.

## Phase 6: First draft
- Fill `novel/writers-brief.md`. A drafting agent writes one file per chapter from the template.
- Every chapter ends with **Inventions** and **Questions**.
- Keep `tracking/` current: story so far, setups and payoffs, who knows what.
- Fill `tools/continuity-rules.json` from the glossary and the brief's Never list; run `python3 tools/continuity_check.py` after every act.
- Review every act against the brief; log fixes in `novel/draft-notes.md`.
- "Progress over polish": get the whole draft down before the author reviews.

## Phase 7: Review passes
Run each as **observations only** (nothing changed until the author picks):
- **Continuity and numbers:** ages, years, counts, distances. Run the checker, and review open rows in `tracking/setups-and-payoffs.md`. These were the most common slips.
- **Copy-edit:** mechanical issues plus a table of style picks for the author (record picks in `style-and-voice.md` Part 3). Don't normalize approved passages.
- **Character depth:** does each major character want, fear, choose and change?
- **Audience and tone:** does it fit the readers named in Part 2 of the style guide?
- **Reader feedback:** measure before rebalancing (e.g. words per thread per act), propose merges or new beats, then let the author choose.
- **Originality:** strongest echoes and title clashes.

## Phase 8: Grounding research (as needed)
- When a background fact needs to hold up (populations, farming, astronomy, physics), run it as its own thread: research, a small model if useful, a short paper with **verified sources**, and the canon numbers it produces logged in the bible and glossary.

## Phase 9: Production
Reading edition, audiobook, cover art, and sharing copies: see `production.md`.

## Phase 10: Records for sharing
- A process log ("how we made it") for people the author wants to show: per step, *Author / Claude / Author / Changed*, tagged "author's own words," "pushed back," "Claude invented." No private details on the page.
- The story map (`story-map/`, a linked-notes vault) once the cast is large: characters, places, motifs, mirrors, themes, background, with boards. It's private canon: never publish it as-is.
- New lines about being human go into the shared Themes doc.

## Memory: what to save, and where
- One memory file per subject (a character thread, a system, the author's preferences), under 4 KB, linked from MEMORY.md with one line.
- Save what a fresh thread would otherwise have to ask the author again: decisions, canon numbers, where outputs live, what's waiting on the author.
- Don't save what the repo already records.
