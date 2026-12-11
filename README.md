# Novel Kit

A blank starting point for writing a novel with Claude. It holds the **structure** of a proven process (the bible, the Decision Log, the outlines, the glossary, the voice guide, the playbook) with every story detail taken out.

**This repo never holds a story.** Each new novel gets its own repo made from this one.

## Start a new novel

1. **Make the story repo.** On GitHub, open this repo and press **Use this template → Create a new repository**. Name it for the book, keep it **private**. (Or hand Claude an empty repo and ask it to copy the kit in.)
2. **Make the Claude project.** Paste `PROJECT_INSTRUCTIONS.md` into the project's instructions after filling in its `{{blanks}}`. Add the story repo to the project.
3. **Seed project memory.** Ask Claude to copy `memory/MEMORY.md` and `memory/author-preferences.md` into the new project's memory.
4. **Pitch.** Dictate or paste your idea into `bible/raw-pitch.md`, exactly as you said it. It is never edited after that.
5. **Bible.** Claude turns the pitch into `bible/story-bible.md`: synopsis, characters, world, and a numbered list of Open Questions. You answer them; each answer becomes a dated Decision Log entry.
6. **Glossary and voice.** Fill `bible/glossary.md` as names appear. Fill the blanks in `bible/style-and-voice.md` (audience, tone, point of view).
7. **Outline.** Build `bible/outline.md` in tiers (Core, Novella, Novel), so the same outline can grow from a short story into a book.
8. **Short story first (optional but useful).** Draft the Core beats as a short story in `drafts/short-story/`. It tests the voice and the ending cheaply.
9. **Design the novel.** Fill `novel/design-doc.md`: narrator, viewpoints, chapter map, approved passages.
10. **Draft.** Fill `novel/writers-brief.md`, then draft chapters with `novel/chapters/00-chapter-template.md`. Every chapter ends with **Inventions** and **Questions**. Review notes go in `novel/draft-notes.md`. Keep `tracking/` current as chapters land, and run `python3 tools/continuity_check.py` after each act.
11. **Review, edition, audio, cover.** See `process/playbook.md` (phases and rules) and `process/production.md` (reading edition, audiobook, cover art, sharing copies).

## What's here

| Path | What it is |
|---|---|
| `PROJECT_INSTRUCTIONS.md` | Template to paste into a new Claude project |
| `CLAUDE.md` | Short rules every Claude session in a story repo loads automatically |
| `memory/` | Starter project memory: index plus your working preferences |
| `bible/raw-pitch.md` | Your original pitch, verbatim, never edited |
| `bible/story-bible.md` | Story bible with the dated **Decision Log** (newest entry wins) |
| `bible/decision-log-archive.md` | Older Decision Log entries, moved out once the live log gets long |
| `bible/glossary.md` | The dictionary: names, places, terms, name rules, pronunciation |
| `bible/outline.md` | Tiered beat outline (Core / Novella / Novel) |
| `bible/style-and-voice.md` | Style and tone guide, your standing preferences plus per-book blanks |
| `novel/design-doc.md` | Novel design: narrator, viewpoints, chapter map, approved passages |
| `novel/writers-brief.md` | Brief a drafting agent follows chapter by chapter |
| `novel/draft-notes.md` | Running review log while drafting |
| `novel/chapters/00-chapter-template.md` | Chapter file shape (with a view marker for the checker) |
| `tracking/setups-and-payoffs.md` | Every planted promise and where it pays off |
| `tracking/who-knows-what.md` | What each character (and the reader) knows, by chapter |
| `tracking/story-so-far.md` | One line per chapter, for fast orientation |
| `tools/continuity_check.py` | Scans chapters for banned words, names in the wrong viewpoint, and leftover blanks |
| `drafts/short-story/` | Short story working draft and clean shareable version |
| `audio/PENDING-REVOICE.md` | Edits waiting for re-narration |
| `process/playbook.md` | The whole process, phase by phase, with the rules learned along the way |
| `process/production.md` | Reading edition, audiobook, cover art, publishing copies |
| `story-map/` | Empty linked-notes vault skeleton for a story map |

## Related, kept outside the kit

- **Themes of being human** (your reusable themes doc): {{THEMES_DOC_LINK}} (the link is in your project memory). Link it from a new book's bible; don't copy it.

## Placeholders

Anything in `{{DOUBLE_BRACES}}` is a blank to fill. Lines starting with `> How to fill:` are instructions; delete them once the section is real.
