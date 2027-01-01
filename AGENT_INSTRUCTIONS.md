# Agent Instructions: Thirukkural Mobile App

Read `PRD.md` first. It says what we are building. This file says how you must work.

## 1. Working rules (strict)
1. **Work one phase at a time, in order.** Never start a phase on your own.
2. **At the end of every phase, STOP.** Post a short summary: what was done, what was tested, what is left, and any questions. Then ask: *"Phase N is complete. Do I have your permission to start Phase N+1?"* Wait for an explicit yes.
3. **Before each phase starts**, list the exact steps you plan to take and wait for the owner's go-ahead on that plan if anything is unclear.
4. **Do not invent** prosody rules, data, commentary text or licences. If something is missing or unclear, ask.
5. **Kural text always comes from the dataset.** Never generate or rewrite it.
6. **Prefer the smallest change.** The data (JSON) and the Alagiduthal logic already exist. Adapt them; do not rewrite them unless the owner approves.
7. Keep secrets and API keys out of the app and out of git. They live only on the backend.
8. Write tests with the code. Show test results at the end of each phase.
9. Do not add accounts, ads, analytics, payments or a kids mode in v1.
10. If a fix needs a bigger change than a few lines, stop, explain, and ask first.

## 2. Phases

### Phase 1: Project setup and data
- Create the repo structure: `backend/`, `mobile/`, `data/`.
- Load the existing Thirukkural JSON. Validate it: 1,330 kurals, 10 per adhikaram, no empty fields, text in Unicode NFC.
- Export it to a SQLite database for the app (Paal, Iyal, Adhikaram, kural, meanings with commentator and licence).
- Create the Expo app shell with navigation and a Tamil/English toggle.
- **Done when:** the validation script passes and the app opens and reads from the local database.
- **Then stop and ask permission.**

### Phase 2: Browse and search
- Browse screens (Paal → Iyal → Adhikaram → kurals → detail), daily kural, local bookmarks.
- Search by number and by Tamil/English keyword, with filters. Use substring matching or FTS5 with the trigram tokenizer, and test it with real Tamil queries (inflected words, joined words).
- Test on a low-end Android device or emulator, including Tamil font rendering and text size.
- **Then stop and ask permission.**

### Phase 3: Alagiduthal
- Adapt the existing Alagiduthal logic (see section 3) and expose it as `POST /alagiduthal` in FastAPI.
- Build the app screen that shows the breakdown and the reason for any failure.
- Handle the free-tier cold start with a "waking up" state, a timeout and a retry.
- **Then stop and ask permission.**

### Phase 4: AI chat
- Reuse the existing RAG logic (FAISS + BAAI embeddings + Claude API) behind `POST /chat`.
- Guardrails: the AI picks kural IDs, the app displays the kural text from the database; reject answers that cite a kural not in the retrieved set; if the best match is weak, say no close kural was found; label answers as AI-generated.
- Add per-device rate limits and a monthly spending cap.
- Build a test set of 20-30 real questions with expected kurals and report the results.
- Add the short privacy note.
- **Then stop and ask permission.**

### Phase 5: Polish, testing and release
- Fix bugs, check accessibility and performance, run all tests.
- Prepare the Google Play build and listing. Do not publish without the owner's approval.
- **Then stop.**

## 3. Alagiduthal: adapting the existing logic (Phase 3)
The logic is already written in Python and is a **pure function** that takes the kural text. Make only the small changes needed to fit the new backend:
- Expose a single entry point, `analyze(kural_text) -> dict`, that returns JSON (no printing, no file or database access inside).
- Normalize input to Unicode NFC.
- Return, per seer: the text, asai pattern, name (vaipaadu), and, for each rule, pass/fail with a reason.

**Known issues found in a review of the existing code. Check each, and fix with minimal edits if confirmed:**
1. **Ending seer (நாள் / மலர் / காசு / பிறப்பு):** it must depend on the asai before the final short *u* (ner + u = காசு, nirai + u = பிறப்பு), not on the consonant of the last letter. In review, அரிது and உலகு came out as காசு when they should be பிறப்பு.
2. **Thalai:** a காய் seer (3 asai ending in ner) must be followed by a ner-start seer. "காய் முன் நிரை" is invalid and must not be accepted as a normal ner→nirai link. Kani seers (3 asai ending in nirai) are not allowed in venba.
3. **One word is not always one seer.** Words can contain more than one seer, and the text may or may not be spaced by seer. Segment seers from the asai, using word breaks only as hints.
4. **Joining across words.** A final ஒற்று, or a final short *u* of குற்றியலுகரம், joins the vowel that starts the next word (including across the line break). Without this, many kurals look wrong.
5. **ஆய்தம் (ஃ)** should behave like an ஒற்று attached to the previous letter, not as a separate asai.
6. **Seer shape check:** mid-line seers must have 2 asai, or 3 asai ending in ner. Reject 1-asai and 4+-asai seers.
7. Remove dead or corrupted constants (for example a broken string in the unused kani-seer set).

**Truth test (mandatory):** run the function over all 1,330 kurals. Every real kural should pass. For any that fail, list them with the reason and report them to the owner instead of hiding or special-casing them. These may be real exceptions or remaining bugs. Also add a small set of deliberately broken lines that must fail for the right reason.

Thodai (monai, etukai) is optional ornament. Show it as information only; never fail a kural for missing it.

## 4. Reporting format at the end of each phase
- **Done:** bullet list
- **Tests:** what was run and the results
- **Open issues / questions**
- **Permission request** for the next phase
