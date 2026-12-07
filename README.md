<div align="center">

<img src="assets/icon.png" width="128" alt="Squirdle app icon">

<img src="assets/banner.svg" alt="Squirdle banner" width="100%">

<br>

**A Wordle-inspired guessing game where every answer is a Pokémon name.**

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![No dependencies](https://img.shields.io/badge/dependencies-none-2f80ed?style=for-the-badge)
![License](https://img.shields.io/badge/use-educational-f2994a?style=for-the-badge)

[Play Online](#-live-demo) · [Features](#-features) · [How to Play](#-how-to-play) · [Run Locally](#-running-locally)

</div>

---

## 📖 About

**Squirdle** is a browser-based word game inspired by Wordle. Players get **six attempts** to identify a hidden **five-letter Pokémon name**, guided by color-coded feedback after each guess.

It is built entirely with **HTML, CSS and vanilla JavaScript**, with no frameworks, no build step and no backend. Open the file and play.

> Based on [squirdle-project](#-credits).

## 📸 Screenshots

<div align="center">

| Daily Mode | Mid-game Feedback | Statistics |
|:---:|:---:|:---:|
| <img src="assets/screenshot-daily.png" alt="Daily mode" width="260"> | <img src="assets/screenshot-gameplay.png" alt="Gameplay feedback" width="260"> | <img src="assets/screenshot-stats.png" alt="Statistics" width="260"> |

| Mobile View | Share Result |
|:---:|:---:|
| <img src="assets/screenshot-mobile.png" alt="Mobile view" width="200"> | <img src="assets/screenshot-share.png" alt="Share result" width="200"> |

</div>

## 🌐 Live Demo

Play here: **https://lipezwx.github.io/squirdle-daily/**
<!-- Enable GitHub Pages (Settings → Pages → Deploy from branch → main) and make sure the entry file is named index.html, or update this link. -->

## ✨ Features

- 📅 **Daily challenge mode**: one new puzzle every day
- ♾️ **Unlimited mode**: random Pokémon names, play as much as you like
- 🔤 **Pokémon-only guesses**: 6 to 9 letter names from Kanto to Galar; non-Pokémon words are rejected
- 🌊 **Tidepool visual identity**: deep-water palette, shell-plate tiles, bubbles on a win
- 🎨 **Color-coded guess feedback**
- ⌨️ **On-screen keyboard** that tracks letter states
- 📱 **Fully dynamic mobile layout**: the board resizes to fit any screen height, instant touch keys, safe-area aware, installable to the home screen
- 📊 **Statistics and streak tracking**
- 💾 **Automatic local progress saving**
- 📋 **Result sharing** via clipboard

## 🎮 How to Play

You have **six attempts** to guess the hidden Pokémon name. After each guess, every tile changes color:

| Color | Meaning |
|:---:|---|
| 🟦 **Aqua** | The letter is in the name and in the **correct position** |
| 🟧 **Shell** | The letter is in the name but in the **wrong position** |
| ⬛ **Rock** | The letter is **not** in the name |

Every guess must be a **real Pokémon name** of the right length. Random words are rejected, and near-misses get a suggestion (e.g. *"Not a Pokémon. Squirtle?"*).

### Game Modes

**📅 Daily Mode**
- Generates a single puzzle each day
- Saves your progress automatically
- Tracks wins and streaks

**♾️ Unlimited Mode**
- Generates random Pokémon names
- Lets you play continuously with no limits

## 🚀 Running Locally

Clone the repository:

```bash
git clone https://github.com/lipezwx/squirdle-daily.git
cd squirdle-daily
```

Then open `index.html` in any modern browser.

Or serve it locally:

```bash
python -m http.server 8000
```

and go to <http://localhost:8000>.

## 🧱 Tech Stack

| Technology | Usage |
|---|---|
| HTML5 | Structure and UI |
| CSS3 | Styling and responsive layout |
| JavaScript (Vanilla) | Game logic, daily puzzle, stats |
| Local Storage API | Progress and statistics persistence |
| Google Fonts | Typography |

## 🗂️ Project Structure

The game lives in a single self-contained file:

```text
index.html
├── User Interface
├── Styling
├── Pokémon Word Database
├── Game Logic
├── Daily Puzzle System
├── Statistics Tracking
└── Share Functionality
```

## 🎨 App Icon

The icon lives at `assets/icon.png` (512×512 PNG). It is used for the README, the in-game logo, the browser favicon, the home-screen icon and `manifest.webmanifest`, so replacing that one file updates it everywhere.

## 💾 Data Storage

Game progress and statistics are saved in your browser through the **Local Storage API**. No server or external database is required, and nothing leaves your device.

## 🗺️ Roadmap

- [ ] Expanded Pokémon database
- [ ] Difficulty levels
- [ ] Hint system
- [ ] Pokédex integration
- [ ] Theme customization
- [ ] Global leaderboard

## 📄 License

This project is intended for **educational and personal use**.
Pokémon and related intellectual property belong to Nintendo, Game Freak, and The Pokémon Company. This project is not affiliated with or endorsed by them.

## 🙌 Credits

Created by **Luiz Felipe Fernando**.
Based on **squirdle-project**.
