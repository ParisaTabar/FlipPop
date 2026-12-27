# FlipPop

A lightweight, modern Windows floating flashcard app powered by a **21-parameter FSRS-6** spaced repetition engine, an interactive **6-tier Leitner mastery schematic**, 3D glassmorphism flip cards, neural pronunciation with offline caching across 20 languages, and trilingual UI support (**EN / DE / FA**).

Created by **[Parisa Tabar](https://github.com/ParisaTabar)**.

## Features

- **FSRS-6 Memory Engine (Single Source of Truth):** 21-parameter adaptive scheduling ($S$, $D$, $R$) with personalized forgetting curve decay ($w_{20}$), convergent same-day reviews, and an append-only `review_logs` table ready for personal optimization.
- **Interactive 6-Tier Leitner Mastery View:** Visual 6-box mastery schematic (`B1`–`B6`) dynamically derived from live FSRS-6 stability ($S$), complete with mini forgetting-curve sparklines, 30-day true retention, daily streak, clickable filters (`Due`, `At Risk`, `Leeches`, `Mastered`, `Archived`), and safe manual controls logged as `Manual`. Includes an optional isolated **Classic Leitner** mode (`1-3-7-14-30-90d` or `1-2-4-8-16d`).
- **Anti-Burnout & Language-Aware Queue:** Configurable Desired Retention (default `85%` for vocabulary) with a daily workload preview, Smart Fuzz load balancing, Descending Retrievability backlog sorting, Leech Guard, daily new-card cap, and anti-semantic-interference ordering.
- **Zero-Reset Windows Scheduler:** Persists queue state, file-sync signatures, and remaining countdown in SQLite so pausing popups or restarting Windows resumes cleanly without resetting cards or mastery order.
- **Floating 3D Glassmorphism Cards:** Frameless native-rounded Windows popup with smooth multi-monitor drag, **double-click to expand/compact**, live Light/Dark themes, Word-First / Meaning-First / Two-Way modes, and read countdown focused on the target word.
- **Dynamic Neural Audio (20 Languages) + Offline Fallback:** Independent pronunciation for the main word, example sentences (natural cadence), synonyms, and optional 3rd language across 5 voice personas, with LRU RAM/disk caching, offline Windows SAPI5 fallback, and automatic language/accent mismatch detection.
- **Levels, AI Prompt Builder & Auto-Sync Folder:** Organize separate `.txt` files or subfolders by level, toggle active decks, set review priority, or generate and paste clean semicolon-delimited (`;`) lists directly from ChatGPT, Gemini, or Claude.
- **Trilingual Interface:** English (`EN`) by default, with live switching to German (`DE`) and Persian (`FA` RTL).

## Vocabulary File Format (`.txt`)

FlipPop supports UTF-8 `.txt` files separated by semicolons (`;`) in 2-, 3-, or 5-column layouts:

```text
Word;Meaning
Word;Meaning;3rd_Language
Word;Meaning;3rd_Language;Synonyms;Example_Sentence
```

Example:

```text
die Wohnung (-en);آپارتمان;;das Apartment;Meine neue Wohnung ist hell und ruhig.
```

## Run from Source

```bash
pip install -r requirements.txt
python FlipPop.py
```

## Windows Installer

<<<<<<< HEAD
Download `FlipPop_Setup.exe` from the [Releases](https://github.com/ParisaTabar/FlipPop/releases) page.

## Build Installer Locally (Windows)

```powershell
python -m PyInstaller --clean -y FlipPop.spec
"C:\Program Files (x86)\Inno Setup 7\ISCC.exe" FlipPop.iss
```
=======

>>>>>>> a3e87263084bec056bbfb6d712a8e3c1f2572c2f
