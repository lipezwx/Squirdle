Squirdle

A browser-based word guessing game inspired by Wordle, featuring Pokémon names as the hidden words. Players have six attempts to identify a five-letter Pokémon name using color-coded feedback. Built entirely with HTML, CSS, and vanilla JavaScript. Based on squirdle-project.

Features
Daily challenge mode
Unlimited play mode
Five-letter Pokémon word database
Color-coded guess feedback
On-screen keyboard
Responsive design for desktop and mobile devices
Game statistics and streak tracking
Automatic local progress saving
Result sharing via clipboard
Gameplay

Players have six attempts to guess the hidden Pokémon name.

Feedback is provided after each guess:

Color	Meaning
Blue	Letter is in the correct position
Orange	Letter exists in the word but is in the wrong position
Dark	Letter is not in the word
Game Modes
Daily Mode
Generates a single puzzle each day.
Saves progress automatically.
Tracks wins and streaks.
Unlimited Mode
Generates random Pokémon names.
Allows continuous play without restrictions.
Technologies
HTML5
CSS3
JavaScript (Vanilla)
Local Storage API
Google Fonts
Project Structure
Plain Text
squirdle-project.html
├── User Interface
├── Styling
├── Pokémon Word Database
├── Game Logic
├── Daily Puzzle System
├── Statistics Tracking
└── Share Functionality
Running the Project

Clone the repository and open the HTML file in any modern browser:

Shell
git clone <repository-url>
cd squirdle

Then open:

Plain Text
squirdle-project.html

Alternatively, serve it locally:

Shell
python -m http.server 8000

and navigate to:

Plain Text
http://localhost:8000
Data Storage

The application stores game progress and statistics locally using the browser's Local Storage API. No server or external database is required.

Future Enhancements
Expanded Pokémon database
Difficulty levels
Hint system
Pokédex integration
Theme customization
Global leaderboard support
License

This project is intended for educational and personal use. Pokémon and related intellectual property belong to Nintendo, Game Freak, and The Pokémon Company.

Created by Luiz Felipe Fernando. Based on squirdle-project.
