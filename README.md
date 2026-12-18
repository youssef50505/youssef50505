<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.png">
  <img src="assets/hero-light.png" width="100%" alt="The Cairo Index — Youssef Hassan. Arabic-first software. Full-stack developer, Trainee at NTG, Cairo, Egypt. An editorial plate showing a 3D seal built from three stacked frames and a mint Y.">
</picture>

**Full-stack developer in Cairo, Egypt — currently a Trainee at NTG.** I build Arabic-first software for real Egyptian contexts: pharmacy operations, Arabic text processing, and small tools that make everyday work legible. I care about tests, release notes, and interfaces that hold up in both Arabic and English.

[Email](mailto:yhsn50505@gmail.com) · [GitHub](https://github.com/youssef50505) · [LinkedIn](https://www.linkedin.com/in/youssef-hassan-ymas-8a41a7358)

---

## 01 / Selected work

### 01 PharmaCore

**Pharmacy operations for the Egyptian market, in Arabic and English.**

PharmaCore is a full pharmacy management system: point of sale, stock and expiry batches, purchasing, suppliers, employees, shifts, payroll, branches and role-based security — priced in EGP and built RTL-first. It ships as a web app and as a Windows desktop app (an Electron shell with a bundled PyInstaller FastAPI sidecar), running on SQLite WAL for a single PC or PostgreSQL 16 across a LAN.

`Python` `FastAPI` `SQLAlchemy` `React 19` `Electron` `SQLite WAL` `PostgreSQL 16` `GPL-3.0`

[Repository](https://github.com/youssef50505/PharmaCore) · [Releases](https://github.com/youssef50505/PharmaCore/releases)

### 02 Matn

**Arabic normalization and search, done properly.**

Matn maps the many spellings of an Arabic word onto one canonical form with ten independent normalization rules, keeps an offset map back to the original characters, and answers in-memory search queries that ignore spelling differences. Errors are documented as RFC 9457 problem documents in English and Arabic.

`Java 21` `Spring Boot 4.2` `Docker` `68 tests` `MIT`

[Repository](https://github.com/youssef50505/matn)

### 03 Tafqeet Desk

**Numbers into Arabic words, ready for a cheque or an invoice.**

Egyptian cheques and formal invoices need the amount written twice: in digits and in Arabic words. Tafqeet Desk converts as you type, gets the Arabic agreement rules right (1, 2, 3–10, 11–99, dual scales), accepts Arabic-Indic and Persian digits, and refuses invalid input with coded Arabic messages. It ships as one portable Windows executable — no installer, no server.

`Electron` `JavaScript` `Windows portable .exe` `MIT`

[Repository](https://github.com/youssef50505/tafqeet-desk)

### 04 Masroufi

**An offline-first expense tracker for the Egyptian pound.**

Log what you spend, see the month by category, and set a monthly budget for each one. Amounts are stored in piasters so totals never drift; Arabic input such as `١٢٥٫٥`, `1,250` and `125.5` parses correctly; everything stays on the device. The web build runs on GitHub Pages.

`Expo` `React Native` `TypeScript` `AsyncStorage` `MIT`

[Repository](https://github.com/youssef50505/masroufi) · [Live demo](https://youssef50505.github.io/masroufi/)

---

## 02 / More in the index

| # | Project | What it is | Stack / notes |
| :--- | :--- | :--- | :--- |
| 05 | **[OpsCheck](https://github.com/youssef50505/opscheck)** | Read-only Linux host audit: graded checks, honest skips, one report as text, JSON or HTML | Bash 4.1+, coreutils, MIT |
| 06 | **[Sanad](https://github.com/youssef50505/sanad)** | Audits a git repository against a GitHub contribution graph: which commits count, who authored the rest, what is stranded on branches | Python 3.10+, git, MIT |
| 07 | **[linux-tasks-ar](https://github.com/youssef50505/linux-tasks-ar)** | Arabic (Egyptian colloquial) Linux Fundamentals workbook: 7 exercise chapters and 19 reference chapters, RTL | Static HTML/CSS/JS · [Live](https://youssef50505.github.io/linux-tasks-ar/) |
| 08 | **[نهج المسلم](https://islamek-aovy.vercel.app/)** | Daily worship companion: Qur'an reading and tafsir, hadith, prayer times, and Qur'anic text search | Next.js · [Live app](https://islamek-aovy.vercel.app/) |
| 09 | **[AI Sign Language Translator](https://github.com/youssef50505/AI-SIGN-TRANSLATOR)** | Browser sign-language translator: MediaPipe hand landmarks, a 42-sign dictionary, a TensorFlow.js classifier you can train yourself, Gemini sentence building | React 19, Vite, Electron · [Live](https://ai-sign-translator.vercel.app/) |
| 10 | **[OptiCore 3D](https://github.com/youssef50505/opticore3d)** | Interactive 3D explorer of optical fiber and cable structure, layer by layer, in Arabic and English | Three.js, TypeScript, Blender model · [Live](https://opticore3d.vercel.app/) |
| 11 | **[PPTX F-35](https://github.com/youssef50505/pptx-f35)** | Eight-slide interactive briefing on the F-35 Lightning II with a real GLB model and a moving camera | model-viewer, esbuild · [Live](https://pptx-f35.vercel.app/) |
| 12 | **[SFAS](https://github.com/youssef50505/SFAS)** | School finance administration: vendors, items, bills, fund requests, collections, reports and notifications | Spring Boot 4.2, Angular 22, Flutter |

**In development:** [Fahmak_3alena](https://github.com/youssef50505/Fahmak_3alena) — a learning platform with adaptive assessments and live classrooms (Spring Boot 4.1, Angular 21, PostgreSQL, Redis). It is unfinished, and its README lists the known limitations. **Team work:** [ORBITX · Mars Sentinel](https://github.com/youssef50505/ORBITX-NASA-SPACE-APP) for the 2026 NASA Space Apps Challenge.

---

## 03 / Contribution weave

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contributions-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/contributions-light.svg">
  <img src="assets/contributions-light.svg" width="100%" alt="Contribution weave of the last 365 days of public GitHub activity. Each vertical thread is one week; cobalt blocks mark active days, brighter for higher GitHub contribution levels.">
</picture>

The plate reads GitHub's public contribution calendar, not a third-party stats widget. Each vertical thread is one week; each rounded block is a day with activity, shaded by GitHub's own level. The calendar is quiet for long stretches and busy in clusters — the weave reports it as it is. [Open the dark plate](https://github.com/youssef50505/youssef50505/blob/main/assets/contributions-dark.svg) or the [light plate](https://github.com/youssef50505/youssef50505/blob/main/assets/contributions-light.svg). Built by [`scripts/build_contributions.py`](https://github.com/youssef50505/youssef50505/blob/main/scripts/build_contributions.py) and refreshed weekly by GitHub Actions.

---

## 04 / Practice

I work across the stack and choose the simplest tool that fits the context. What I reach for, and where it shows up in code:

| Layer | Tools | Seen in |
| :--- | :--- | :--- |
| Backend | Python · FastAPI · SQLAlchemy · Alembic · pytest; Java 21 · Spring Boot · Spring Security · JPA | PharmaCore, Matn, SFAS |
| Frontend & mobile | React 19 · TypeScript · Vite · Tailwind CSS; Angular; Flutter / Dart; Expo / React Native | PharmaCore, Masroufi, AI Sign Language Translator, SFAS, نهج المسلم |
| Desktop & delivery | Electron · PyInstaller sidecar · Docker · GitHub Actions · tagged releases | PharmaCore, Matn, Tafqeet Desk, Masroufi |
| Data | PostgreSQL 16 · SQLite WAL · Redis · in-memory indexes | PharmaCore, Matn, SFAS, Fahmak_3alena |
| 3D & applied AI | Three.js · model-viewer (GLB) · Blender (bpy) · Unity · MediaPipe · TensorFlow.js · Gemini API | OptiCore 3D, PPTX F-35, ORBITX, AI Sign Language Translator, this repo |

**How I try to work**

- **Arabic first, not translated last.** RTL layouts, Arabic input parsing (Arabic-Indic digits, decimal separators), Arabic error messages and documentation.
- **Tests before claims.** CI runs on the real stack; suites cover the rules that are easy to get wrong — Arabic normalization, number agreement, money parsing, API auth.
- **Ship the release, then write it down.** Tagged releases with built artifacts, plus docs, architecture notes, and known limitations left visible.

---

## 05 / Colophon

**The Cairo Index** is my corner of GitHub: part editorial index, part engineering dossier. It is built from the same repository it describes.

- **Palette** — ink `#0B0D10`, paper `#F3EEE3`, cobalt `#2447FF`, vermilion `#FF5A2E`, mint `#9FE8C8`. Each colour has a job: ground, type, structure, signal, and one living spark.
- **Type** — Space Grotesk (display), IBM Plex Mono (labels), IBM Plex Sans Arabic (العربية), all under the SIL Open Font License.
- **Fig. 01 · Index Seal** — three stacked square frames (0° / 45° / 0°) form a khatam, an eight-pointed geometry found across Islamic art, with a mint Y rising through the centre. It is a real object, scripted in [`art/blender/seal.py`](https://github.com/youssef50505/youssef50505/blob/main/art/blender/seal.py), rendered with Cycles, and exported as [`assets/index-seal.stl`](https://github.com/youssef50505/youssef50505/blob/main/assets/index-seal.stl).
- **Contribution weave** — drawn directly from GitHub's public contribution calendar by [`scripts/build_contributions.py`](https://github.com/youssef50505/youssef50505/blob/main/scripts/build_contributions.py). No third-party stats cards, no tracking pixels.

The khatam in the seal is also a quiet nod to the Qur'an and the Arabic language, which stay a steady part of my life outside code. If you would like to read or listen: [Qur'an](https://quran.com/) · [Recitations](https://mp3quran.net/ar) · [A recitation on Spotify](https://open.spotify.com/album/485V9nMD70JTzbdYpxPp4W).

_Thanks for reading to the bottom of the index._
