# FlipPop ✨

A lightweight, modern Windows floating flashcard app powered by an **FSRS v4.5-inspired** spaced repetition engine, 3D glassmorphism flip cards, neural pronunciation with offline caching, and trilingual support (**EN / DE / FA**).

Created by **[Parisa Tabar](https://github.com/ParisaTabar)**.

## Features
- **Floating 3D Glassmorphism Cards:** Click freely to flip back and forth; optional continuous review mode with Previous/Next navigation.
- **Smart Memory Scheduling (FSRS v4.5):** Adaptive stability & difficulty curves (`Again`, `Hard`, `Good`, `Easy`) with two-way review.
- **Neural Audio + Offline Cache:** High-quality voices for English, German, and Persian cached locally with offline Windows SAPI fallback.
- **Levels & Auto-Sync Folder:** Organize separate `.txt` files or subfolders by level, toggle active decks, set priority order, or paste AI prompt outputs directly to create `.txt` decks.
- **Trilingual UI:** English by default, with live switching to German (`DE`) and Persian (`FA` RTL).
![Uploading image.png…]()

## Run from Source
```bash
pip install -r requirements.txt
python FlipPop.py

Windows Installer
Download FlipPop_Setup.exe from the Releases page.


