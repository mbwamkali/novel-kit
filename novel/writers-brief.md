# Writer's brief: "{{BOOK_TITLE}}," first draft

You are writing a first draft of a novel from a finished outline. Follow the outline and the bible exactly. Do not invent major plot. Where you must invent small details, keep them small and list them at the end of each chapter under "Inventions."

## Read first
1. `novel/design-doc.md`: the design doc. The chapter map is the plan; "Details" holds approved passages.
2. `bible/story-bible.md`: the story bible. The Decision Log wins over anything older.
3. `bible/glossary.md` (names and name rules) and `bible/style-and-voice.md`.
4. Source drafts: {{e.g. drafts/short-story/...}}.
5. Approved passages to use as written (polish lightly only): {{paths}}.

## Voice
- {{Person and tense}}. Close on each chapter's viewpoint character ({{codes}}).
- {{Narrator rule}}.
- Audience: {{audience}}. Plain, warm, specific. Short sentences when it hurts. Humor is allowed and wanted.
- {{Journal / record rule, e.g. journals are never pasted as pages; a journal line opens into a scene.}}

## Names (hard rules)
- {{Per viewpoint: what each character is called. Copy from the glossary's Name rules column.}}

## Never
> Copy every "background only" item from the bible here, plus every reveal the reader must not get early.
- {{Never ...}}
- No graphic violence or gore. {{Adjust per book.}}

## Each chapter
- Follow its row in the chapter map: Focus, Mirror or joy, and "Hands off on" (the closing image).
- Include the placed scenes listed for it.
- Length: about {{1,600 to 1,900}} words (the whole book should land near {{95,000}}).
- One file per chapter: `novel/chapters/NN-short-title.md`, starting with `# NN. Title`. Use `00-chapter-template.md`.
- Put `<!-- view: CODE -->` under the title so the continuity checker knows the viewpoint.
- End each file with "Inventions:" (a short list) and "Questions:" (anything the outline didn't settle).
- After each chapter, update `tracking/story-so-far.md`, add any new setups to `tracking/setups-and-payoffs.md`, and record what characters learn in `tracking/who-knows-what.md`.
- Before acting on a reveal, check `tracking/who-knows-what.md` (especially the "Never learns" table).

## Check your work as you go
- Before each chapter, re-read the end of the previous chapter and the chapter map rows on either side, so the chapters flow: closing image into opening, no repeated beats, time and ages consistent.
- After every few chapters, run `python3 tools/continuity_check.py` and fix every error, then stop and review the ones just written against this brief: the voice, the name rules, the tone, the themes and mirrors in the map, and the "Never" list. Fix drift before moving on, and note what you fixed in `novel/draft-notes.md`.
- It's a draft. Progress over perfection: don't stall on polish.
