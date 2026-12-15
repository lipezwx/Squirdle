<div align="center">

<a href="https://squirdle-daily.vercel.app/"><img src="assets/social-preview.png" alt="Squirdle: guess the hidden Pokémon in six tries" width="100%"></a>

### The daily Pokémon Wordle. Every answer is a Pokémon, from Kanto to Paldea.

<a href="https://squirdle-daily.vercel.app/"><img src="https://img.shields.io/badge/▶_Play_now-squirdle--daily.vercel.app-35d0e0?style=for-the-badge&labelColor=06212b" alt="Play now"></a>

![1025 Pokémon](https://img.shields.io/badge/Pokédex-1025_Pokémon-f4b34c?style=flat-square&labelColor=0b3442)
![Gen I to IX](https://img.shields.io/badge/regions-Kanto_→_Paldea-35d0e0?style=flat-square&labelColor=0b3442)
![English, Português, Español](https://img.shields.io/badge/languages-EN_·_PT_·_ES-35d0e0?style=flat-square&labelColor=0b3442)
![Free](https://img.shields.io/badge/free-no_ads,_no_account-8fb7c2?style=flat-square&labelColor=0b3442)
![Installable](https://img.shields.io/badge/PWA-installable_·_offline-8fb7c2?style=flat-square&labelColor=0b3442)
![Vanilla JS](https://img.shields.io/badge/vanilla_JS-zero_dependencies-8fb7c2?style=flat-square&labelColor=0b3442)

</div>

---

<img src="assets/demo.gif" alt="A game of Squirdle: two guesses, the region and silhouette hints, then Squirtle solved in three" width="280" align="right">

**Squirdle** is a Wordle-style guessing game for Pokémon fans. A Pokémon is hidden behind a row of tiles. You get six guesses, every guess has to be a real Pokémon name, and the tiles tell you which letters are right.

- 📅 **Daily puzzle**: the same Pokémon for everyone, new at midnight. Keep your streak alive.
- ♾️ **Unlimited mode**: play as many as you want, with no early repeats. Pick the generations you want, from Gen I only to all nine.
- 📍 **Region hint**: stuck? Reveal where the Pokémon debuted, from Kanto (Gen I) to Paldea (Gen IX).
- 🌀 **Silhouette hint**: *Who's that Pokémon?* See the hidden Pokémon's shape.
- 🌎 **English, Português, Español**: picks your language automatically, switch any time.
- 🎵 **Pokémon music**: one tap plays Pokémon mixes from [sloppyboy radio](https://www.youtube.com/@sloppyboyradio) while you guess.
- 🔤 **5 to 11 letters**: from Ditto to Fletchinder, the length changes every round.
- 🟦 **Spoiler-free sharing**: post your grid in the group chat without giving the answer away.
- 📊 **Stats**: games played, win rate, streaks and a guess distribution.
- 📱 **Made for phones**: instant touch keys, fits any screen, add it to your home screen and play offline.

Open it, play it. No sign-up, no ads, nothing to install.

<br clear="right">

## 🎮 How to play

Guess the hidden Pokémon in **6 tries**. Each guess must be a real Pokémon name with the same number of letters as the answer. After each guess the tiles change color:

| Tile | Meaning |
|:---:|---|
| 🟦 **Aqua** | Right letter, right spot |
| 🟧 **Shell** | The letter is in the name, but in another spot |
| ⬛ **Rock** | The letter is not in the name |

Typos are caught before they cost you a turn: type `charmandex` and Squirdle asks *"Not a Pokémon. Charmander?"*

### Hints

Two hints sit right above the board. Using one is never a secret: your shared result says so.

- **Region** shows where the hidden Pokémon debuted.
- **Silhouette** shows its shape on a *Who's that Pokémon?* card. The silhouette is drawn in the page from the artwork, so the picture itself is never shown or linked.

| Region | Gen | Dex | | Region | Gen | Dex |
|---|:---:|---|---|---|:---:|---|
| Kanto | I | #001–151 | | Kalos | VI | #650–721 |
| Johto | II | #152–251 | | Alola | VII | #722–809 |
| Hoenn | III | #252–386 | | Galar | VIII | #810–898 |
| Sinnoh | IV | #387–493 | | Hisui | VIII | #899–905 |
| Unova | V | #494–649 | | Paldea | IX | #906–1025 |

### Share your result

```text
Squirdle #15 3/6 (8 letters, region + silhouette hints)
⬛🟧🟧🟦⬛🟧⬛⬛
🟧⬛⬛⬛⬛🟧🟦🟦
🟦🟦🟦🟦🟦🟦🟦🟦
https://squirdle-daily.vercel.app/
```

## 📸 Screenshots

<div align="center">

| Daily puzzle | Silhouette hint | Pick generations | Em português |
|:---:|:---:|:---:|:---:|
| <img src="assets/screenshots/daily.png" width="200" alt="Daily puzzle with two guesses and the region hint revealed"> | <img src="assets/screenshots/silhouette.png" width="200" alt="Who's that Pokémon? card showing Squirtle's silhouette"> | <img src="assets/screenshots/generations.png" width="200" alt="Generation picker in Unlimited with Gen I to III selected"> | <img src="assets/screenshots/result.png" width="200" alt="Result sheet in Portuguese with stats and guess distribution"> |

</div>

## 🎲 How the Pokémon are picked

A plain random pick feels unfair fast: the same name twice in a week, four 7-letter puzzles in a row, a run of Kanto. Squirdle uses a small scheduler instead (all of it lives in `index.html`):

1. **The pool.** All 1025 species from [PokeAPI](https://pokeapi.co/). Every name is accepted as a guess, but only plain one-word names of 5 to 11 letters can be the answer (966 Pokémon). *Mr. Mime*, *Ho-Oh* or *Iron Valiant* are never the answer.
2. **The word length.** Each length earns credit every round, weighted by the square root of how many Pokémon have that length. The length with the most credit, plus a random nudge, is chosen, and never the same length two rounds in a row. Common lengths (6 to 9) show up most, short and long names still come regularly.
3. **The Pokémon.** Each length has its own shuffled deck, so no Pokémon repeats until every name of that length was used. The last third of a deck moves to the back half of the next one, and a pick is skipped ahead if it comes from the same region as the previous answer.
4. **Daily vs Unlimited.** Daily replays the scheduler from puzzle #1 with a fixed seed over the whole Pokédex, so every player gets the same Pokémon without a server. Unlimited keeps its own scheduler in your browser, runs it over the generations you picked, and never deals you today's daily answer.

Over a simulated 3,000 days this gives: the first 347 puzzles are all different, no Pokémon comes back within 155 days, no length twice in a row, and the lengths split roughly 9% / 17% / 21% / 20% / 17% / 11% / 4% from 5 to 11 letters.

## 🚀 Run it locally

```bash
git clone https://github.com/lipezwx/squirdle.git
cd squirdle
python -m http.server 8000
```

Then open <http://localhost:8000>. Opening `index.html` straight from disk works too, minus offline mode.

When new Pokémon come out, run `python tools/build_dex.py` and paste the line it prints into the `DEX` string in `index.html`.

## 🧱 Under the hood

| | |
|---|---|
| `index.html` | The whole game: layout, styles, Pokédex, scheduler, translations, hints, music player, stats and sharing. No build step, no framework. |
| `sw.js` | Offline support. The page is fetched fresh when you are online and served from cache when you are not. |
| `manifest.webmanifest` | Lets you install Squirdle to your home screen. |
| `tools/build_dex.py` | Rebuilds the Pokédex list from PokeAPI's open data. |
| `assets/` | App icon in every size, social preview, screenshots. |

Progress, stats, your language, your generations and your Unlimited deck are saved in your browser's local storage. Nothing leaves your device. Pokémon artwork is loaded from the [PokeAPI sprites](https://github.com/PokeAPI/sprites) repository. The YouTube player is only loaded when you tap the music button.

To change the music, edit the `MUSIC.mixes` list near the top of the script in `index.html`: each entry is a YouTube video id and a title.

## 🗺️ Roadmap

- [x] Every Pokémon up to Gen IX
- [x] Region hint
- [x] Fair randomizer with no early repeats
- [x] Offline play
- [x] Portuguese and Spanish translations
- [x] Pick a generation in Unlimited
- [x] Silhouette hint
- [x] Pokémon music from sloppyboy radio

Ideas and bug reports are welcome in [Issues](https://github.com/lipezwx/squirdle/issues).

## 💙 Spread the word

If Squirdle made your morning, share your grid with friends or in your Pokémon Discord and ⭐ star this repo. Each shared result carries a link back to the game.

## 📄 License and credits

Made by **Luiz Felipe Fernando** ([@lipezwx](https://github.com/lipezwx)). Free for personal and educational use.

Pokémon data and artwork via [PokeAPI](https://pokeapi.co/). Music by [sloppyboy radio](https://www.youtube.com/@sloppyboyradio) on YouTube. The app icon is Squirtle's face from *Pokémon Shuffle*. Pokémon and all related names are trademarks of Nintendo, Game Freak and The Pokémon Company. Squirdle is a fan project and is not affiliated with or endorsed by them.
