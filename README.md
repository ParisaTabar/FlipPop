# FlipPop ✨

A lightweight, modern Windows floating flashcard app powered by an **FSRS v4.5-inspired** spaced repetition engine, 3D glassmorphism flip cards, neural pronunciation with offline caching, and trilingual support (**EN / DE / FA**).

Created by **[Parisa Tabar](https://github.com/ParisaTabar)**.

## Features
- **Floating 3D Glassmorphism Cards:** Click freely to flip back and forth; optional continuous review mode with Previous/Next navigation.
- **Smart Memory Scheduling (FSRS v4.5):** Adaptive stability & difficulty curves (`Again`, `Hard`, `Good`, `Easy`) with two-way review.
- **Neural Audio + Offline Cache:** High-quality voices for English, German, and Persian cached locally with offline Windows SAPI fallback.
- **Levels & Auto-Sync Folder:** Organize separate `.txt` files or subfolders by level, toggle active decks, set priority order, or paste AI prompt outputs directly to create `.txt` decks.
- **Trilingual UI:** English by default, with live switching to German (`DE`) and Persian (`FA` RTL).

## Run from Source
```bash
pip install -r requirements.txt
python FlipPop.py

Windows Installer
Download FlipPop_Setup.exe from the Releases page.

https://gemini.google.com/app/9e8da43a28281352#:~:text=txt%0Apython%20FlipPop.py-,Windows%20Installer,from%20the%20Releases%20page.,-%D8%AA%D8%A3%DB%8C%DB%8C%D8%AF%20%D9%85%D9%88%D9%81%D9%82%DB%8C%D8%AA%3A%20%D9%87%D8%B1