<div align="center">

<img src="logo.png" alt="FlipPop Logo" width="92" />

# FlipPop ✨

**Floating 3D flashcards with FSRS-6 memory science, 6-box Leitner clarity, and natural neural voice — offline-ready for Windows.**

[![Release](https://img.shields.io/badge/release-v1.4.0-7c5ce6?style=flat-square)](https://github.com/ParisaTabar/FlipPop/releases)
[![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11%20x64-0ea5e9?style=flat-square)](#download--install)
[![Memory Engine](https://img.shields.io/badge/engine-FSRS--6%20%2B%20Leitner-10b981?style=flat-square)](#under-the-hood)
[![Audio](https://img.shields.io/badge/neural%20TTS-20%20languages-f472b6?style=flat-square)](#why-flippop)
[![UI](https://img.shields.io/badge/UI-EN%20%7C%20DE%20%7C%20FA%20(RTL)-f59e0b?style=flat-square)](#why-flippop)

[Download](https://github.com/ParisaTabar/FlipPop/releases) · [Features](#why-flippop) · [Screenshots](#screenshots) · [Deck Format](#deck-file-format-txt) · [Run from Source](#run-from-source) · [Roadmap](#flippop-pro-coming-soon)

</div>

---

FlipPop is a lightweight, local-first Windows flashcard app built to make vocabulary learning feel effortless instead of another chore. Install the desktop app with **no account, no coding, and no complex setup** — import a simple `.txt` word list (or generate one with ChatGPT, Gemini, or Claude), let cards float gently onto your screen while you work, and review with **FSRS-6** scheduling already tuned for language learning.

Most flashcard apps lock you into dated menus or turn spaced repetition into a black box. FlipPop keeps the experience calm, visual, and transparent:

### Why FlipPop?

- 🧠 **Smart 6-box Leitner powered by FSRS-6:** Every card moves visually from **Box 1 (New)** to **Box 6 (Mastered)** based on how long it actually sticks in memory — no conflicting timers. Toggle **Classic Leitner** (`1-3-7-14-30-90d` or `1-2-4-8-16d`) anytime if you prefer fixed day steps.
- 🪟 **Floating 3D glassmorphism cards:** Cards appear softly in the corner of your screen, drag smoothly across multiple monitors (remembering where you put them), flip in 3D, and **double-click to expand or shrink** (`424×338` ↔ `660×490`). The read-focus timer waits on the **target word**, not the translation.
- 🔊 **Natural neural voice across 20 languages:** Listen independently to the main word, example sentences (slightly slower cadence), synonyms, and an optional 3rd language across **5 voice personas** — backed by fast RAM/disk caching and an offline Windows SAPI5 fallback.
- 🛡️ **Built-in accent & script guard:** Detects when a card's text doesn't match its selected voice language (for example, a German word accidentally tagged as Persian) and warns you right inside the card or dashboard with a one-click auto-fix.
- ✨ **AI-to-deck in seconds:** Set a count and topic, copy the built-in clean prompt into ChatGPT, Gemini, or Claude, and paste the output directly (or drop UTF-8 `.txt` files into your auto-sync folder). Each file or subfolder becomes its own prioritized deck.
- 🔒 **Local-first & zero-reset scheduler:** Everything lives locally in SQLite on your machine — no forced cloud sync, no ads, and no telemetry. Pause automatic popups for a session anytime; your boxes, streaks, and queue order stay intact and resume automatically when Windows restarts.
- 🌍 **Clean, calm trilingual UI:** Switch live between **English (`EN`)**, **German (`DE`)**, and **Persian (`FA` RTL)**, toggle **Light / Dark mode**, and tap inline **`!`** info buttons for plain-language explanations without clutter.

### Under the hood

Completely invisible until you want to inspect it sits a modern spaced-repetition engine: **21-parameter FSRS-6** scheduling (with personalized forgetting curve decay $w_{20} = 0.1542$ and convergent same-day review updates), an append-only `review_logs` table with `Manual` action isolation (`review_type = 4`) so manual edits keep future optimizer training clean, **Descending Retrievability** backlog sorting, **Smart Fuzz** load balancing, **Leech Guard** (default 6 lapses: highlight or archive), daily new-word caps with a live **workload estimator**, and anti-semantic-interference spacing — running in Python + `pywebview` (Edge WebView2) with WAL-mode SQLite and LRU audio caching (`64` in RAM / `80 MB` on disk).

**Quick links:** [Releases](https://github.com/ParisaTabar/FlipPop/releases) · [Screenshots](#screenshots) · [Deck Format](#deck-file-format-txt) · [Build Locally](#build-installer-locally) · [FlipPop Pro](#flippop-pro-coming-soon)

---

## Screenshots

<p align="center">
  <img src="docs/screenshots/dashboard-dark.png" alt="FlipPop Dashboard — Dark Mode" width="820" />
  <br />
  <sub><i>Dashboard & 6-Box Leitner Mastery View — Dark Mode</i></sub>
</p>

<p align="center">
  <img src="docs/screenshots/dashboard-light.png" alt="FlipPop Dashboard — Light Mode" width="820" />
  <br />
  <sub><i>Dashboard & 6-Box Leitner Mastery View — Light Mode</i></sub>
</p>

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/screenshots/popup-card.png" alt="Floating 3D Flip Card" width="100%" />
      <br />
      <sub><i>Floating 3D Card — Drag, Flip & Double-Click Expand</i></sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/screenshots/dashboard-fa.png" alt="Persian RTL Interface" width="100%" />
      <br />
      <sub><i>Full Persian RTL Interface with Inline Help Tips</i></sub>
    </td>
  </tr>
</table>

---

## Quick Feature Overview

| Area | What you get in `v1.4.0` |
| :--- | :--- |
| **Memory Scheduling** | 21-parameter FSRS-6 (default `85%` target retention for vocabulary) + optional Classic Leitner |
| **Mastery Schematic** | Interactive 6-box view (`B1`–`B6`) with live recall %, forgetting-curve sparklines, streak & 30-day success rate |
| **Anti-Burnout Tools** | Workload estimator, daily new-word cap, Smart Fuzz load balancing, Fading & Tricky word filters |
| **Languages & Voice** | 20 neural TTS languages (`EN`, `DE`, `FA`, `FR`, `ES`, `IT`, `TR`, `AR`, `RU`, `ZH`, `JA`, `KO`, `PT`, `NL`, `SV`, `PL`, `HI`, `UR`, `EL`, `HE`) + 5 personas + SAPI5 offline |
| **Card Interaction** | Two-way / Word-First / Meaning-First, word/example/3rd-lang audio, native drag, double-click resize |
| **Privacy & Storage** | Local SQLite (`%LOCALAPPDATA%\FlipPop\flippop.db`), no account needed |

---

## Download & Install

Download the latest **`FlipPop_Setup.exe`** (Windows 10/11, 64-bit) from the **[Releases](https://github.com/ParisaTabar/FlipPop/releases)** page.

- Upgrades generally preserve your existing flashcards, decks, and FSRS-6 review history in `%LOCALAPPDATA%\FlipPop`.
- Optional Windows startup launch (`--silent`) brings FlipPop back in the background after restart.

---

## Deck File Format (`.txt`)

Create a UTF-8 `.txt` file separated by semicolons (`;`) in 2-, 3-, or 5-column layouts — no headers required:

```text
Word;Meaning
Word;Meaning;3rd_Language
Word;Meaning;3rd_Language;Synonyms;Example_Sentence
```

Example (German → Persian with synonyms & sentence):

```text
die Wohnung (-en);آپارتمان;;das Apartment;Meine neue Wohnung ist hell und ruhig.
die Sprache (-n);زبان;;die Mundart, das Idiom;Eine neue Sprache zu lernen braucht Geduld.
```

> **Tip:** Drop multiple `.txt` files (or subfolders like `A1/`, `A2/`) inside your Auto-Sync folder to manage separate decks with custom priority order.

---

## Run from Source

```bash
git clone [https://github.com/ParisaTabar/FlipPop.git](https://github.com/ParisaTabar/FlipPop.git)
cd FlipPop
pip install -r requirements.txt
python FlipPop.py
```

### Build Installer Locally

```powershell
python -m PyInstaller --clean -y FlipPop.spec
"C:\Program Files (x86)\Inno Setup 7\ISCC.exe" FlipPop.iss
```

---

## FlipPop Pro (Coming Soon)

Planned optional add-ons currently previewed inside the app:

- 💡 **Context-Aware AI Examples** — diverse sentences tailored to your CEFR level (`A1`–`C1`).
- 📋 **Smart Clipboard & Screen Capture** — instant capture, translation, and deck saving from PDFs or browsers.
- 🎙️ **Voice Shadowing & Accent Coach** — record yourself and get pronunciation feedback.
- 🎯 **Focus-Aware Smart Scheduler** — automatically pauses popups during fullscreen calls, movies, or games.
- ☁️ **Cloud Sync & Personal FSRS-6 Optimizer** — sync across devices and tune all 21 parameters to your own review history.

---

<div align="center">

Built with care by **[Parisa Tabar](https://github.com/ParisaTabar)** · Star ⭐ the repo if FlipPop helps your language journey!

</div>