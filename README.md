<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.png">
  <img src="assets/hero-light.png" width="100%" alt="The Cairo Index. Youssef Hassan. Arabic-first software. Full-stack developer, Trainee at NTG, Cairo, Egypt. An editorial plate showing a 3D seal built from three stacked frames and a mint Y.">
</picture>

**Full-stack developer in Cairo, Egypt, currently a Trainee at NTG.** I build Arabic-first software for real Egyptian contexts: pharmacy operations, Arabic text processing, and small tools that make everyday work legible. I care about tests, release notes, and interfaces that hold up in both Arabic and English.

[Email](mailto:yhsn50505@gmail.com) · [GitHub](https://github.com/youssef50505) · [LinkedIn](https://www.linkedin.com/in/youssef-hassan-ymas-8a41a7358)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/typed-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/typed-light.svg">
  <img src="assets/typed-light.svg" width="100%" alt="A hairline plate with the sentence: Arabic-first software, built in Cairo. The sentence is written out one letter at a time when the page loads, then stays still.">
</picture>

`00` [Now](#00--now) · `01` [Selected work](#01--selected-work) · `02` [The shelf](#02--the-shelf) · `03` [Weave](#03--contribution-weave) · `04` [Toolkit](#04--toolkit) · `05` [How I work](#05--how-i-work) · `06` [Arabic, handled](#06--arabic-handled) · `07` [The ledger](#07--the-ledger) · `08` [Play](#08--play) · `09` [Try it now](#09--try-it-now) · `10` [Off the clock](#10--off-the-clock) · `11` [Colophon](#11--colophon)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/rule-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/rule-light.svg">
  <img src="assets/rule-light.svg" width="100%" alt="A hairline index rule with tick marks and a vermilion playhead travelling along it.">
</picture>

## 00 / Now

**[Fahmak 3alena](https://github.com/youssef50505/Fahmak_3alena)** is the thing on my desk: a learning platform with adaptive quizzes, an integrity monitor, an AI study assistant and live tutoring rooms, in Spring Boot 4.1 and Angular 21 over PostgreSQL and Redis. It is unfinished and says so: its README lists the known limitations.

**[ORBITX · Mars Sentinel](https://github.com/youssef50505/ORBITX-NASA-SPACE-APP)** is the team build from the 2026 NASA Space Apps Challenge: six simulation modules over one NASA HiRISE terrain model of Jezero Crater, from a zero-CDN WebGL digital twin to a Unity rover and an Unreal planetary pass. I worked on it with the team, not alone.

**[PharmaCore](https://github.com/youssef50505/PharmaCore)** ships often: fourteen tagged releases since 30 November, the newest a Windows installer with a software bill of materials attached.

---

## 01 / Selected work

### 01 · PharmaCore

**The problem.** An Egyptian pharmacy runs on a counter, a cash drawer, and stock that expires. PharmaCore is the system for that counter: point of sale, stock held as expiry batches, purchasing, suppliers, employees, shifts, payroll, branches and role-based security, priced in EGP and RTL-first rather than translated at the end.

**What it does.** It ships twice: as a web app, and as a Windows desktop app: an Electron shell around a bundled PyInstaller FastAPI sidecar. Local Mode keeps one PC on SQLite in WAL mode; LAN Multi-POS puts several counters on one PostgreSQL 16 server. It drives 80mm and 58mm thermal printers silently, kicks the cash drawer over ESC/POS, scans GS1 2D barcodes and exports a backup to USB.

**The engineering worth looking at.** The whole backend suite runs in one pytest process against a throwaway database with shared state reset between modules, so CI exercises the real stack instead of mocks. Schema changes go through Alembic. The desktop shell is split by concern (window, security, sidecar, hardware, backup, updater) with an architecture map checked into the repo.

`Python` `FastAPI` `SQLAlchemy` `Alembic` `PostgreSQL 16` `SQLite WAL` `React 19` `TypeScript` `Vite 8` `Tailwind CSS 4` `Electron` `PyInstaller` `GPL-3.0`

[Repository](https://github.com/youssef50505/PharmaCore) · [Releases](https://github.com/youssef50505/PharmaCore/releases)

### 02 · Matn

**The problem.** The same Arabic word is written several ways (hamza forms, ta marbuta, diacritics, tatweel), so a search that matches characters misses the word the reader meant.

**What it does.** Matn maps every common spelling onto one canonical form with ten independent normalization rules, keeps an offset map back to the original characters, and answers in-memory index queries that ignore spelling differences. Errors come back as RFC 9457 problem documents.

**The engineering worth looking at.** 68 tests cover every rule, the offset map back to the source text, idempotence and empty input. The defaults are deliberately conservative: nothing that changes how a word reads is on by default, while the index runs the stricter pass, so search is insensitive to differences the reader should still see. A red test fails the build; the artifact is a 27.8 MB executable jar, and the image is on GHCR.

`Java 21` `Spring Boot 4.2` `Docker` `GHCR` `68 tests` `MIT`

[Repository](https://github.com/youssef50505/matn)

### 03 · Tafqeet Desk

**The problem.** An Egyptian cheque or formal invoice carries the amount twice: in figures, and in Arabic words. Getting the words wrong voids the paper.

**What it does.** Tafqeet Desk converts pounds and piasters into Arabic words as you type, and refuses what it cannot write with a coded Arabic message instead of a guess. It ships as one portable Windows executable: no installer, no admin rights, nothing left in the registry.

**The engineering worth looking at.** The agreement rules are the product: 1, 2, 3–10, 11–99, and the dual scales (ألفا، مليونا), plus Arabic-Indic and Persian digits and every separator a clerk might type. Fifteen tests run on Node's built-in test runner, CI covers Node 20 and 22, and pushing a tag builds the exe on a Windows runner and attaches it to the release.

`Electron 45` `JavaScript` `node:test` `GitHub Actions` `MIT`

[Repository](https://github.com/youssef50505/tafqeet-desk)

### 04 · Masroufi

**The problem.** A budget in Egyptian pounds is easy to keep for a week and hard to keep for a month, especially offline.

**What it does.** Masroufi logs spending, shows the month by category and sets a monthly budget for each one. It is an Expo app, so the same code runs on the phone and in the browser; the web build is on GitHub Pages.

**The engineering worth looking at.** Money is stored in piasters, so totals never drift; input like `١٢٥٫٥`, `1,250` and `125.5` all parse to the same number; nothing leaves the device. 23 unit tests cover the money parsing and the expense maths.

`Expo` `React Native` `TypeScript` `AsyncStorage` `MIT`

[Repository](https://github.com/youssef50505/masroufi) · [Live demo](https://youssef50505.github.io/masroufi/)

---

## 02 / The shelf

Everything else worth opening, one line each.

**05 · [OpsCheck](https://github.com/youssef50505/opscheck)** audits a Linux host read-only: graded checks, honest skips, one report as text, JSON or HTML. `Bash 4.1+` `MIT`

**06 · [Sanad](https://github.com/youssef50505/sanad)** audits a git repository against a GitHub contribution graph: which commits count, who authored the rest, what is stranded on a branch. `Python 3.10+` `MIT`

**07 · [لينكس بالمصري](https://github.com/youssef50505/linux-tasks-ar)** turns Linux Fundamentals into an Arabic (Egyptian colloquial) workbook: 7 exercise chapters and 19 reference chapters, RTL. `Static HTML` `MIT` · [Live](https://youssef50505.github.io/linux-tasks-ar/)

**08 · [نهج المسلم](https://islamek-aovy.vercel.app/)** is a daily worship companion: Qur'an reading and tafsir, hadith, prayer times, and Qur'anic text search. `Next.js` · [Live app](https://islamek-aovy.vercel.app/)

**09 · [AI Sign Language Translator](https://github.com/youssef50505/AI-SIGN-TRANSLATOR)** reads hand landmarks with MediaPipe, classifies a 42-sign dictionary with a TensorFlow.js model you can train yourself, and builds sentences with Gemini. `React 19` `Vite` `Electron` `MIT` · [Live](https://ai-sign-translator.vercel.app/)

**10 · [OptiCore 3D](https://github.com/youssef50505/opticore3d)** explores optical fibre and cable structure in 3D, layer by layer, in Arabic and English. `Three.js` `TypeScript` `Blender` `MIT` · [Live](https://opticore3d.vercel.app/)

**11 · [PPTX F-35](https://github.com/youssef50505/pptx-f35)** is an eight-slide briefing on the F-35 Lightning II with a real GLB model and a moving camera. `model-viewer` `esbuild` `MIT` · [Live](https://pptx-f35.vercel.app/)

**12 · [SFAS](https://github.com/youssef50505/SFAS)** runs school finance administration: vendors, items, bills, fund requests, collections, reports and notifications, behind two roles. `Spring Boot 4.2` `Angular 22` `Flutter` `MIT`

**13 · [بنك أسئلة سبرينج بوت](https://github.com/youssef50505/Spring_bank_mcq)** is 248 Spring Boot questions, each with the four options, the correct one marked and an Arabic explanation of why. One HTML file, no JavaScript, RTL. `HTML` `MIT`

**14 · [rx-reader](https://github.com/youssef50505/rx-reader)** reads a prescription: multiple readings, an agreement pass and a check against an Egyptian drug database. `FastAPI` · fork

---

## 03 / Contribution weave

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contributions-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/contributions-light.svg">
  <img src="assets/contributions-light.svg" width="100%" alt="Contribution weave of the last 365 days of public GitHub activity. Each vertical thread is one week; cobalt blocks mark active days, brighter for higher GitHub contribution levels.">
</picture>

The plate reads GitHub's public contribution calendar directly, not a third-party stats widget. Each vertical thread is one week; each rounded block is a day with activity, shaded by GitHub's own level. The calendar is quiet for long stretches and busy in clusters, and the weave reports it as it is. The plate draws itself once as it loads, then holds still. [Open the dark plate](https://github.com/youssef50505/youssef50505/blob/main/assets/contributions-dark.svg) or the [light plate](https://github.com/youssef50505/youssef50505/blob/main/assets/contributions-light.svg). Built by [`scripts/build_contributions.py`](https://github.com/youssef50505/youssef50505/blob/main/scripts/build_contributions.py) and refreshed weekly by GitHub Actions.

---

## 04 / Toolkit

What I reach for, grouped by the job, with the code that proves each group is in use.

**Backend.** `Python` `FastAPI` `SQLAlchemy` `Alembic` `pytest` · `Java 21` `Spring Boot` `Spring Security` `Spring Data JPA` `MapStruct`
<br>*Seen in PharmaCore, Matn, SFAS, Fahmak 3alena.*

**Web.** `React 19` `TypeScript` `Vite` `Tailwind CSS` · `Angular` `RxJS` `Vitest` · `Next.js`
<br>*Seen in PharmaCore, SFAS, Fahmak 3alena, نهج المسلم.*

**Mobile & desktop.** `Expo` `React Native` `AsyncStorage` · `Flutter` `Dart` · `Electron` `PyInstaller`
<br>*Seen in Masroufi, SFAS, PharmaCore, Tafqeet Desk.*

**Data.** `PostgreSQL` `SQLite WAL` `Redis` `H2` · in-memory indexes
<br>*Seen in PharmaCore, SFAS, Fahmak 3alena, Matn.*

**Ship.** `Docker` `GitHub Actions` `GHCR` `GitHub Pages` `electron-builder` · tagged releases with built artifacts
<br>*Seen in Matn, Tafqeet Desk, Masroufi, PharmaCore.*

**3D & applied AI.** `Three.js` `model-viewer` `Blender (bpy)` · `MediaPipe` `TensorFlow.js` `Gemini API`
<br>*Seen in OptiCore 3D, PPTX F-35, AI Sign Language Translator, and the ORBITX team build, which also carries Unity and Unreal modules.*

---

## 05 / How I work

- **Arabic first, not translated last.** RTL layouts, Arabic input parsing (Arabic-Indic digits, decimal separators), Arabic error messages and documentation.
- **Tests before claims.** CI runs on the real stack; suites cover the rules that are easy to get wrong: Arabic normalization, number agreement, money parsing, API auth.
- **Ship the release, then write it down.** Tagged releases with built artifacts, plus docs, architecture notes, and known limitations left visible.
- **Fix the cause, then the comment.** When a guard or a test turns out to be the wrong shape, the stale sentence that describes it is part of the bug.

---

## 06 / Arabic, handled

Arabic is not a translation step at the end for me; it is the first constraint. Four things I have had to get right, each one in a repository you can open:

**Spelling.** The same word arrives with harakat or without, with `أ` in one record and `ا` in the next, with `ة` in a title and `ه` in a search box. [Matn](https://github.com/youssef50505/matn) applies ten independent rules and keeps an offset map back to the original characters, so a search hit points at the user's own text, harakat included. Display keeps the spelling the reader expects; the index folds it harder. ([`ArabicNormalizer.java`](https://github.com/youssef50505/matn/blob/main/src/main/java/io/github/youssef50505/matn/normalize/ArabicNormalizer.java) · [the ten switches](https://github.com/youssef50505/matn/blob/main/src/main/java/io/github/youssef50505/matn/normalize/NormalizationOptions.java))

**Money in words.** A cheque carries the amount twice, and a wrong word voids the paper. [Tafqeet Desk](https://github.com/youssef50505/tafqeet-desk) writes pounds and piasters in Arabic with the agreement rules (1, 2, 3–10, 11–99, the dual scales ألفا and مليونا), reads Arabic-Indic, Persian and full-width digits, and refuses what it cannot read with a coded Arabic message instead of a guess. ([`src/tafqeet.js`](https://github.com/youssef50505/tafqeet-desk/blob/main/src/tafqeet.js))

**Numbers people type.** `١٢٥٫٥`, `1,250` and `125.5` are one amount to a person and three different strings to a parser. [Masroufi](https://github.com/youssef50505/masroufi) stores money as integer piasters so a month's total never drifts, and parses all three forms. ([`expenses.ts`](https://github.com/youssef50505/masroufi/blob/main/src/lib/expenses.ts))

**Direction.** RTL is a layout decision, not a mirror at the end: counters, invoices and reports in [PharmaCore](https://github.com/youssef50505/PharmaCore) are built RTL-first with EGP pricing, and it drives 80 mm and 58 mm thermal printers and a cash drawer over ESC/POS.

---

## 07 / The ledger

Numbers, not adjectives. Everything here was read from the repositories themselves on **19 December 2026**, and the ones that can move are linked to where they move.

| What | Count | Where it comes from |
| :--- | ---: | :--- |
| Public repositories | 33 | [the account](https://github.com/youssef50505?tab=repositories), 2 of them forks |
| Tagged releases | 17 | PharmaCore 14, Tafqeet Desk 2, Matn 1 |
| Windows installers downloaded | 38 | 34 PharmaCore, 4 Tafqeet Desk |
| Tests in four suites | 123 | Matn 68, Masroufi 23, xo-game 17, Tafqeet Desk 15 |
| Repositories running CI on every push | 8 | PharmaCore, Matn, Tafqeet Desk, Masroufi, SFAS, Fahmak 3alena, Spring bank, xo-game |
| Apps you can open right now | 7 | [09 / Try it now](#09--try-it-now) |

PharmaCore's fourteen releases run from `v2.0.1` on 30 November to `v2.0.15` on 12 December, each with a Windows installer and, since `v2.0.11`, a software bill of materials for the API and the web app. The download count is small and honest: this is software for a counter, not a product with a launch.

---

## 08 / Play

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/xo-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/xo-light.svg">
  <img src="assets/xo-light.svg" width="100%" alt="An animated tic-tac-toe board playing a nine-move drawn game: a cobalt X and a vermilion O alternate until the board is full and the result reads DRAW.">
</picture>

**Fig. 03 · XO.** Nine moves, both sides playing the best move available, and the board ends level. [The real game](https://github.com/youssef50505/xo-game) is one plain HTML page, in English and Arabic, and it plays with a keyboard alone; its opponent never loses, so a draw is the best a player can get. This plate is that game, played back. [Play it](https://youssef50505.github.io/xo-game/)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/tafqeet-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/tafqeet-light.svg">
  <img src="assets/tafqeet-light.svg" width="100%" alt="A plate showing the amount 1,250.75 EGP on the left and, on the right, the same amount written out in Arabic words, being written right to left.">
</picture>

**Fig. 04 · Tafqeet.** 1,250.75 in figures, and the same amount written out the way a cheque is filled in. The words are the app's own output, produced by running its converter on that amount, not a mock-up: فقط ألف ومائتان وخمسون جنيهاً مصرياً وخمسة وسبعون قرشاً لا غير. [Tafqeet Desk](https://github.com/youssef50505/tafqeet-desk) is one portable Windows exe.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/matn-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/matn-light.svg">
  <img src="assets/matn-light.svg" width="100%" alt="A four-row plate: each row shows an Arabic word as it is written, the normalization rule, and the single canonical form it becomes.">
</picture>

**Fig. 05 · Matn.** Four spellings, one form. Every row is a case from [Matn's](https://github.com/youssef50505/matn) own test suite: harakat dropped, tatweel removed, ta marbuta folded for the index, alef seats unified. The rule is named on the left and the canonical form is what a search actually matches.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/quiz-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/quiz-light.svg">
  <img src="assets/quiz-light.svg" width="100%" alt="A quiz plate showing one Spring Boot question with four options; the correct option D is marked in mint, with the Arabic explanation underneath.">
</picture>

**Fig. 06 · Quiz.** Question 1 of 248 from the [Spring Boot question bank](https://github.com/youssef50505/Spring_bank_mcq), answered. The real page is one HTML file with no JavaScript: it marks the correct option in green and explains the answer in Arabic, and you scroll through all 248. This plate replays the first one.

---

## 09 / Try it now

Seven things that open in a browser, no install, no account. Each link was requested and answered on 19 December 2026.

| | What you get |
| :--- | :--- |
| **[XO](https://youssef50505.github.io/xo-game/)** | Tic-tac-toe against an opponent that never loses. Keyboard only, English and Arabic. |
| **[Masroufi](https://youssef50505.github.io/masroufi/)** | The expense tracker, running as a web build of the same Expo app. |
| **[لينكس بالمصري](https://youssef50505.github.io/linux-tasks-ar/)** | Linux Fundamentals as an Egyptian Arabic workbook, RTL, 7 exercise chapters. |
| **[نهج المسلم](https://islamek-aovy.vercel.app/)** | Qur'an reading and tafsir, hadith, prayer times, Qur'anic text search. |
| **[AI Sign Language Translator](https://ai-sign-translator.vercel.app/)** | Hand landmarks read in the browser, 42 signs, sentences built from them. |
| **[OptiCore 3D](https://opticore3d.vercel.app/)** | Optical fibre and cable structure, layer by layer, Arabic and English. |
| **[PPTX F-35](https://pptx-f35.vercel.app/)** | Eight slides on the F-35 with a real GLB model and a moving camera. |

---

## 10 / Off the clock

Outside code, the Qur'an and the Arabic language stay a steady part of my life. The khatam in the seal and the ten rules in Matn come from the same place. If you would like to read or listen: [Qur'an](https://quran.com/) · [Recitations](https://mp3quran.net/ar) · [A recitation on Spotify](https://open.spotify.com/album/485V9nMD70JTzbdYpxPp4W).

---

## 11 / Colophon

**The Cairo Index** is my corner of GitHub: part editorial index, part engineering dossier. It is built from the same repository it describes.

- **Palette.** Ink `#0B0D10`, paper `#F3EEE3`, cobalt `#2447FF`, vermilion `#FF5A2E`, mint `#9FE8C8`. Each colour has a job: ground, type, structure, signal, and one living spark.
- **Type.** Space Grotesk (display), IBM Plex Mono (labels), IBM Plex Sans Arabic (العربية), all under the SIL Open Font License.
- **Fig. 01 · Index Seal.** Three stacked square frames (0° / 45° / 0°) form a khatam, an eight-pointed geometry found across Islamic art, with a mint Y rising through the centre. It is a real object, scripted in [`art/blender/seal.py`](https://github.com/youssef50505/youssef50505/blob/main/art/blender/seal.py), rendered with Cycles, and exported as [`assets/index-seal.stl`](https://github.com/youssef50505/youssef50505/blob/main/assets/index-seal.stl).
- **Fig. 02 · Live type.** The line under the hero is one SVG with a clip that opens a letter at a time, then freezes. It writes once and does not repeat, so the page stops moving while you read it.
- **Fig. 03–06 · The plates.** XO, Tafqeet, Matn and the quiz question are drawn by [`art/build_play.py`](https://github.com/youssef50505/youssef50505/blob/main/art/build_play.py), dark and light from one set of tokens. The Tafqeet plate's words come from running [`src/tafqeet.js`](https://github.com/youssef50505/tafqeet-desk/blob/main/src/tafqeet.js) on the amount; the Matn plate's rows are copied from [`ArabicNormalizerTest.java`](https://github.com/youssef50505/matn/blob/main/src/test/java/io/github/youssef50505/matn/normalize/ArabicNormalizerTest.java).
- **Contribution weave.** Drawn from GitHub's public contribution calendar by [`scripts/build_contributions.py`](https://github.com/youssef50505/youssef50505/blob/main/scripts/build_contributions.py). No third-party stats cards, no tracking pixels.
- **Motion.** Seven plates move, and all of them are SMIL inside an SVG file: no JavaScript, no external service, no tracking. Only two of them loop, and neither carries a sentence: the index rule under the hero, at 18 seconds a pass, and the XO game, at 19 seconds a game. The other five play once and then hold still, so the page stops moving while you read it, and nothing that carries text ever disappears from the plate. Every plate is authored so its finished state is the attribute default, which means a browser that does not animate it still shows the whole plate, and a failed image never takes the page's meaning with it.
- **Repo map.** `assets/` holds the plates, `art/` the sources that render them, `scripts/` the weave, `.github/workflows/` the weekly refresh. [`art/README.md`](https://github.com/youssef50505/youssef50505/blob/main/art/README.md) documents the pipeline and how to rebuild every plate.

_Thanks for reading to the bottom of the index._
