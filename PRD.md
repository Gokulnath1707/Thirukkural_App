# PRD: Thirukkural Mobile App

> For any AI agent or collaborator: read this file for **what** we are building. Read `AGENT_INSTRUCTIONS.md` for **how to work** (phase by phase, with the owner's permission before each phase).

## 1. Objective
Build a mobile app (Android first, via Expo / React Native) for exploring the Thirukkural, the 1,330 couplets of Thiruvalluvar.

This is a personal-goal and learning project. There is no monetization. Success means a finished, accurate, well-built app published on the Google Play Store as the final step, in about 2-3 months.

**What makes it worth building**
1. **Alagiduthal**: shows the Kural Venba grammar breakdown of any kural, with the reason when something fails.
2. **Grounded AI chat**: the user asks about their life or a topic, and the app suggests relevant kurals and explains their essence in simple language.
3. A clean, fast, offline-friendly reading and search experience.

## 2. Users
- Tamil enthusiasts and general readers
- Students and kids learning Tamil
- Researchers (served mainly by the structured data and Alagiduthal output)

## 3. Features (v1)

### 3.1 Browse
Paal → Iyal → Adhikaram → 10 kurals → kural detail. This is the home screen. A kural detail shows Tamil text, English text, and meanings (Tamil and English) with the commentator named. Includes a daily kural and local bookmarks.

### 3.2 Search
Search by kural number, or by Tamil/English keyword across kural text and meanings. Optional filter by Paal, Iyal or Adhikaram. Works offline on the device. Must handle inflected Tamil words.

### 3.3 Alagiduthal
The user picks a kural (or types a couplet) and sees the grammatical breakdown: letters, asai, seer, thalai, and the ending seer. If a rule fails, the app says which rule and why. Thodai (monai, etukai, etc.) is shown as an informational extra, never as pass/fail. Runs on a Python backend API.

### 3.4 AI chat
The user asks a question and gets relevant kurals plus a simple explanation.
- Kural text always comes from the dataset, never written by the AI.
- If no kural matches well, the app says so.
- Answers are labelled as AI-generated guidance.
- Per-device rate limits and a spending cap on the AI API.

### 3.5 Later (not v1)
Kids mode (small, self-made content set, no dependency on a creator), transliteration search, offline Alagiduthal.

## 4. Existing assets
- **Thirukkural data**: ready in JSON.
- **Alagiduthal logic**: ready, written in Python.
- **RAG work**: an existing Python web app already has a RAG chat (FAISS + BAAI embeddings + Claude API). Reuse its logic; leave the web app unchanged.

## 5. Architecture (short)
- **App**: Expo (React Native), with the kural data bundled locally in SQLite so browse and search work offline.
- **Backend**: one Python FastAPI service on a free tier, with two endpoints: `/alagiduthal` and `/chat`.
- **Free-tier note**: the backend may sleep when idle, so the app shows a "waking up" message on the first request.
- **Privacy**: no accounts in v1; bookmarks stay on the device; a short privacy note explains that chat questions go to an AI provider.

## 6. Data note
Kural text is public domain. Only use commentaries and translations that are public domain or have an open licence, and record the source and licence for each. Do not copy modern copyrighted commentary.

## 7. Phases
1. Project setup and data
2. Browse and search
3. Alagiduthal (backend API and screen)
4. AI chat
5. Polish, testing and Play Store release

Each phase needs the owner's permission before it starts (see `AGENT_INSTRUCTIONS.md`).

## 8. Out of scope for v1
Accounts and login, ads or payments, kids mode, iOS release, scraping or downloading third-party content.
