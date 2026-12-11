# Production: edition, audiobook, cover, copies

What works, and the traps to skip. Tools and prices change: check current versions before reusing anything here.

## Reading edition (PDF + EPUB)

- **Goal:** reads well on a tablet or e-reader and prints cleanly. One build makes the HTML page, a paged PDF and an EPUB from the chapter files.
- **Shape:** true 5.5 × 8.5 in pages; part and chapter in the running head; page numbers in the contents; the cover as page one with the title set in HTML over a clean image.
- **How it was built:** a build script plus a pagination library for print-style pages and a hyphenation library. Pages laid out at true size and scaled whole with a CSS transform (scaling the font reflowed lines on phones).
- **Front matter:** placeholder by choice: sample blurbs in brackets, an invented imprint, zero ISBNs, and the author's disclaimer ("For display purposes only. Not an actual copyright."). Author credit is the author; Claude credited for drafting assistance.
- **Verify:** render several pages to images and look at them before delivering.
- **Rebuild** after every major edit, then send copies (see Sharing copies).

> Keep the build script and its settings in the story repo so any thread can rebuild.

## Audiobook

**Before any rendering**
1. **Engine:** research current text-to-speech options (license, cost, quality, voice range). Compare a short sample in each; local engines can sound too young or too flat, and some are ruled out by non-commercial licenses.
2. **Cast audition:** one reel with a short line per major character in candidate voices. The author picks a keep-list; everyone else uses the narrator voice.
3. **Decide the voices before any full run.** Re-rendering after a cast change costs the whole budget again.
4. **Pronunciation:** a respelling list applied **only to engine text**, never to the story. Pull names and terms from the glossary's Pronunciation column; add a rule whenever a take mispronounces something.
5. **Budget:** estimate characters × credits before each run and get the author's go-ahead. Run in batches, with a status update every 5 to 10 minutes.

**Script build**
- A script builder turns chapters into segments: speaker tag, voice preset, plain text, `pause_after_ms` (1.5 s between entries worked well).
- **Key speaker overrides by a stable chapter slug, not its number.** Renumbering chapters otherwise breaks them.
- **Save every line as its own clip, named by a hash of its text and voice.** Then an edit re-renders only the changed lines, and unchanged clips are reused for free.

**Stitch and package**
- Join clips with their pauses; normalize loudness (about -18 LUFS, peaks under -1.5 dB); one MP3 per chapter; act files; an M4B with chapter marks.
- **Read-along EPUB** (EPUB 3 Media Overlays): time sentences from word timestamps (a local speech-to-text model, matched to the text), not proportional guesses. Run an EPUB validator. Not every reading app plays read-along audio; test on the ones your readers use.

**Keep it current**
- Every edit to a narrated chapter gets a row in `audio/PENDING-REVOICE.md`. Re-voice in batches when the author says go.
- **Listen check:** after rendering, transcribe locally with a speech-to-text model and diff against the script to find misreads; send the author a short review list.

## Cover art

- Generate through an image service's API, with open models where possible. Some paid models only run from the author's own sign-in: save the workflow to their account, the author presses Run, then download the outputs.
- **Never ask for, print or store an API key.** Keys come from the environment's network secret.
- No titles in the generated image. Add titles in a separate layout step.
- Work in rounds with a contact sheet per round; keep a prompt file per version.

## Sharing copies

- After every major rebuild, copy the PDF, EPUB and audio to the author's cloud folder and local folder (paths in project memory).
- Large files: GitHub needs Git LFS for big audio and EPUB files. Device copy tools may cap file size; split big files into parts and join them on the device.

## Records

- Commit every build script and output path change to the book's repo, so the next thread can rebuild without re-deriving anything.
