<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cairo-circuit/hero-dark.svg">
  <img src="assets/cairo-circuit/hero-light.svg" width="100%" alt="Youssef Hassan — Cairo Circuit, an animated 3D portfolio seal">
</picture>

# Youssef Hassan

**Full-stack developer · Cairo, Egypt · NTG trainee**

I build Arabic-first software across web, mobile, desktop and interactive 3D.

[Email](mailto:yhsn50505@gmail.com) · [LinkedIn](https://www.linkedin.com/in/youssef-hassan-ymas-8a41a7358) · [GitHub](https://github.com/youssef50505)

[Current focus](#current-focus) · [Selected work](#selected-work) · [Toolkit](#toolkit) · [Arcade](#arcade) · [Directory](#project-directory)

</div>

## Current focus

I'm building [Fahmak 3alena](https://github.com/youssef50505/Fahmak_3alena), an Arabic learning platform with adaptive quizzes and tutoring. My team also built [ORBITX](https://github.com/youssef50505/ORBITX-NASA-SPACE-APP) for NASA Space Apps.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/typed-dark.svg">
  <img src="assets/typed-light.svg" width="100%" alt="Arabic-first software, built in Cairo">
</picture>

## Selected work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cairo-circuit/pharma-dark.svg">
  <img src="assets/cairo-circuit/pharma-light.svg" width="100%" alt="PharmaCore project illustration">
</picture>

**[PharmaCore](https://github.com/youssef50505/PharmaCore)** — Arabic-first pharmacy ERP with point of sale, expiry batches, purchasing and branch operations. Runs on the web and as a Windows desktop app.<br>
<sub>FastAPI · React · PostgreSQL · Electron</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cairo-circuit/orbitx-dark.svg">
  <img src="assets/cairo-circuit/orbitx-light.svg" width="100%" alt="ORBITX · Mars Sentinel project illustration">
</picture>

**[ORBITX · Mars Sentinel](https://github.com/youssef50505/ORBITX-NASA-SPACE-APP)** — A team project for NASA Space Apps, combining Martian terrain simulation with interactive 3D experiences.<br>
<sub>WebGL · Unity · Unreal</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cairo-circuit/fahmak-dark.svg">
  <img src="assets/cairo-circuit/fahmak-light.svg" width="100%" alt="Fahmak 3alena project illustration">
</picture>

**[Fahmak 3alena](https://github.com/youssef50505/Fahmak_3alena)** — An in-progress learning platform with adaptive quizzes, study assistance and live tutoring rooms.<br>
<sub>Spring Boot · Angular · PostgreSQL · Redis</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cairo-circuit/opticore-dark.svg">
  <img src="assets/cairo-circuit/opticore-light.svg" width="100%" alt="OptiCore 3D project illustration">
</picture>

**[OptiCore 3D](https://github.com/youssef50505/opticore3d)** — A bilingual 3D explorer for optical fibre and cable structure, with an exploded view.<br>
<sub>Three.js · TypeScript · Blender</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cairo-circuit/matn-dark.svg">
  <img src="assets/cairo-circuit/matn-light.svg" width="100%" alt="Matn project illustration">
</picture>

**[Matn](https://github.com/youssef50505/matn)** — Arabic text normalization and search with offsets mapped back to the original text.<br>
<sub>Java · Spring Boot · Docker</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cairo-circuit/sign-dark.svg">
  <img src="assets/cairo-circuit/sign-light.svg" width="100%" alt="AI Sign Translator project illustration">
</picture>

**[AI Sign Translator](https://github.com/youssef50505/AI-SIGN-TRANSLATOR)** — Browser-based hand tracking and sign classification with a trainable model.<br>
<sub>MediaPipe · TensorFlow.js · React</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cairo-circuit/tafqeet-dark.svg">
  <img src="assets/cairo-circuit/tafqeet-light.svg" width="100%" alt="Tafqeet Desk project illustration">
</picture>

**[Tafqeet Desk](https://github.com/youssef50505/tafqeet-desk)** — A portable desktop tool that writes Egyptian currency amounts in Arabic words.<br>
<sub>Electron · JavaScript · Node.js</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cairo-circuit/masroufi-dark.svg">
  <img src="assets/cairo-circuit/masroufi-light.svg" width="100%" alt="Masroufi project illustration">
</picture>

**[Masroufi](https://github.com/youssef50505/masroufi)** — An EGP expense tracker with monthly budgets and category reports across mobile and web.<br>
<sub>Expo · React Native · TypeScript</sub>

## Arabic in practice

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/tafqeet-dark.svg">
  <img src="assets/tafqeet-light.svg" width="100%" alt="An amount in Egyptian pounds written in Arabic words">
</picture>

[Tafqeet Desk](https://github.com/youssef50505/tafqeet-desk) converts figures to Arabic words using number agreement rules. For example, 1,250.75 EGP becomes **فقط ألف ومائتان وخمسون جنيهاً مصرياً وخمسة وسبعون قرشاً لا غير**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/matn-dark.svg">
  <img src="assets/matn-light.svg" width="100%" alt="Four Arabic spellings normalized to canonical forms">
</picture>

[Matn](https://github.com/youssef50505/matn) normalizes spelling for search while retaining offsets into the source text. For example, **أحمد** and **احمد** can share a search form.

## Engineering notes

- **Arabic input.** [Matn](https://github.com/youssef50505/matn) preserves source offsets during normalization. [Tafqeet Desk](https://github.com/youssef50505/tafqeet-desk) handles Arabic number agreement.
- **Money and hardware.** [Masroufi](https://github.com/youssef50505/masroufi) stores amounts in integer piasters. [PharmaCore](https://github.com/youssef50505/PharmaCore) supports expiry batches and thermal printing.
- **Delivery.** I use tests and CI to check business rules, and keep release notes and project limitations visible in each repository.

<details>
<summary>Inside the projects</summary>

- [PharmaCore releases](https://github.com/youssef50505/PharmaCore/releases) include Windows builds. Its desktop app supports local SQLite and a PostgreSQL-backed LAN setup.
- [Matn’s normalizer](https://github.com/youssef50505/matn/blob/main/src/main/java/io/github/youssef50505/matn/normalize/ArabicNormalizer.java) applies independent Arabic normalization rules and tracks source offsets.
- [Tafqeet’s converter](https://github.com/youssef50505/tafqeet-desk/blob/main/src/tafqeet.js) handles Arabic number agreement and multiple digit forms.
- [Masroufi’s expense logic](https://github.com/youssef50505/masroufi/blob/main/src/lib/expenses.ts) keeps money in integer piasters.

</details>

## Toolkit

**Backend**<br>
<img src="assets/cairo-circuit/tech-python.svg" width="28" height="31" alt=""> Python &nbsp; <img src="assets/cairo-circuit/tech-fastapi.svg" width="28" height="31" alt=""> FastAPI &nbsp; <img src="assets/cairo-circuit/tech-java.svg" width="28" height="31" alt=""> Java &nbsp; <img src="assets/cairo-circuit/tech-spring.svg" width="28" height="31" alt=""> Spring Boot

**Web**<br>
<img src="assets/cairo-circuit/tech-react.svg" width="28" height="31" alt=""> React &nbsp; <img src="assets/cairo-circuit/tech-angular.svg" width="28" height="31" alt=""> Angular &nbsp; <img src="assets/cairo-circuit/tech-typescript.svg" width="28" height="31" alt=""> TypeScript

**Mobile & desktop**<br>
<img src="assets/cairo-circuit/tech-flutter.svg" width="28" height="31" alt=""> Flutter &nbsp; <img src="assets/cairo-circuit/tech-dart.svg" width="28" height="31" alt=""> Dart &nbsp; <img src="assets/cairo-circuit/tech-electron.svg" width="28" height="31" alt=""> Electron

**Data & delivery**<br>
<img src="assets/cairo-circuit/tech-postgres.svg" width="28" height="31" alt=""> PostgreSQL &nbsp; <img src="assets/cairo-circuit/tech-redis.svg" width="28" height="31" alt=""> Redis &nbsp; <img src="assets/cairo-circuit/tech-docker.svg" width="28" height="31" alt=""> Docker &nbsp; <img src="assets/cairo-circuit/tech-git.svg" width="28" height="31" alt=""> Git &nbsp; <img src="assets/cairo-circuit/tech-githubactions.svg" width="28" height="31" alt=""> Actions

**3D & AI**<br>
<img src="assets/cairo-circuit/tech-threejs.svg" width="28" height="31" alt=""> Three.js &nbsp; <img src="assets/cairo-circuit/tech-blender.svg" width="28" height="31" alt=""> Blender &nbsp; <img src="assets/cairo-circuit/tech-unity.svg" width="28" height="31" alt=""> Unity &nbsp; <img src="assets/cairo-circuit/tech-tensorflow.svg" width="28" height="31" alt=""> TensorFlow &nbsp; <img src="assets/cairo-circuit/tech-gemini.svg" width="28" height="31" alt=""> Gemini

## Arcade

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/xo-dark.svg">
  <img src="assets/xo-light.svg" width="100%" alt="An animated game of tic-tac-toe">
</picture>

**[Open the arcade](https://youssef50505.github.io/youssef50505/)** · [XO repository](https://github.com/youssef50505/xo-game)

Play tic-tac-toe, memory matching and the reaction timer in the browser.

## Live demos

- [OptiCore 3D](https://opticore3d.vercel.app/) — explore optical fibre layers.
- [AI Sign Translator](https://ai-sign-translator.vercel.app/) — try browser hand tracking.
- [Masroufi](https://youssef50505.github.io/masroufi/) — track expenses in the web app.
- [Linux بالمصري](https://youssef50505.github.io/linux-tasks-ar/) — read the Arabic Linux workbook.
- [F-35 briefing](https://pptx-f35.vercel.app/) — open the interactive presentation.

## Project directory

Every public repository in this index is linked below. Some are learning exercises, presentations or forks. Open each repository for its scope and status.

### Applications & platforms

- [PharmaCore](https://github.com/youssef50505/PharmaCore) — Pharmacy operations and point of sale
- [SFAS](https://github.com/youssef50505/SFAS) — School finance administration
- [Fahmak 3alena](https://github.com/youssef50505/Fahmak_3alena) — Learning and tutoring platform
- [MoneyMate](https://github.com/youssef50505/moneymate) — Personal finance dashboard
- [Masroufi](https://github.com/youssef50505/masroufi) — EGP expense tracker · [Web app](https://youssef50505.github.io/masroufi/)
- [SkyElite Private Jets](https://github.com/youssef50505/SkyElite-Private-Jets) — Charter booking platform
- [MedCore](https://github.com/youssef50505/java_mange_hospital) — Java hospital management desktop app
- [Tafqeet Desk](https://github.com/youssef50505/tafqeet-desk) — Arabic amounts in words
- [rx-reader](https://github.com/youssef50505/rx-reader) — Prescription extraction and review · fork
- [Matn](https://github.com/youssef50505/matn) — Arabic normalization and search API

### 3D, AI & games

- [ORBITX](https://github.com/youssef50505/ORBITX-NASA-SPACE-APP) — Team Mars simulation project
- [NASA Space Apps](https://github.com/youssef50505/NASASPACEAPPS) — Space Apps repository
- [OptiCore 3D](https://github.com/youssef50505/opticore3d) — Optical fibre 3D explorer
- [AI Sign Translator](https://github.com/youssef50505/AI-SIGN-TRANSLATOR) — Hand-sign recognition
- [XO Game](https://github.com/youssef50505/xo-game) — Tic-tac-toe · [Play](https://youssef50505.github.io/xo-game/)
- [F-35 briefing](https://github.com/youssef50505/pptx-f35) — Interactive presentation

### Tools & learning

- [OpsCheck](https://github.com/youssef50505/opscheck) — Read-only Linux health checks
- [Sanad](https://github.com/youssef50505/sanad) — Git contribution audit
- [Spring](https://github.com/youssef50505/Spring) — Arabic Spring guide
- [Spring bank MCQ](https://github.com/youssef50505/Spring_bank_mcq) — Spring question bank
- [Physics bank](https://github.com/youssef50505/ph_bank) — Physics questions with Arabic explanations
- [Linux tasks AR](https://github.com/youssef50505/linux-tasks-ar) — Arabic Linux workbook
- [Dart tasks](https://github.com/youssef50505/dart_task_in_school_NTG) — Dart exercises
- [Flutter exam solutions](https://github.com/youssef50505/flutter_exam_sol) — Flutter practical revision
- [Java tutorial](https://github.com/youssef50505/java_tetorial) — Arabic Java reference
- [Java project guide](https://github.com/youssef50505/hellow) — Three Java project walkthroughs
- [Library](https://github.com/youssef50505/library) — Library system documentation
- [Spring presentation](https://github.com/youssef50505/SringPPTX) — Web presentation on Spring
- [DAWAI presentation](https://github.com/youssef50505/dawai-presentation) — Digital medicine pitch deck
- [NTG training](https://github.com/youssef50505/traning_ntg) — Responsive landing page practice
- [Novatorem](https://github.com/youssef50505/novatorem) — Profile template fork
- [Final project](https://github.com/youssef50505/final-project-implement) — Repository placeholder
- [gh](https://github.com/youssef50505/gh) — Empty repository

## Contribution activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contributions-dark.svg">
  <img src="assets/contributions-light.svg" width="100%" alt="Public GitHub contribution calendar over the last year">
</picture>

The calendar uses public GitHub activity and is refreshed weekly.

## Beyond code

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cairo-circuit/quran-dark.svg">
  <img src="assets/cairo-circuit/quran-light.svg" width="100%" alt="An animated geometric illustration for the Qur’an">
</picture>

[Qur’an](https://quran.com/) · [Recitations](https://mp3quran.net/ar) · [Recitation on Spotify](https://open.spotify.com/album/485V9nMD70JTzbdYpxPp4W) · [Music playlist](https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M)

---

<div align="center">

**[Get in touch](mailto:yhsn50505@gmail.com)**

<sub>Cairo Circuit · <a href="art/build_cairo_circuit.py">Illustration source</a></sub>

</div>
