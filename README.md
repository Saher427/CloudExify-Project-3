# Python Quiz Game

**Name:** Saher Irfan
**Registration No:** CX-INT-2026-PY-0035
**Internship:** CloudExify Python Internship 2026 — Month 2, Project 3

## Description

A command-line interactive quiz game built in Python. Questions are
pulled from an 18-question bank and shuffled randomly each round, so
every playthrough feels different. The game tracks the player's
score, gives instant feedback after every answer, calculates a final
percentage and letter grade, and keeps a persistent high score across
sessions.

## How to Run

```
python3 quiz_game.py
```

No extra libraries are needed — `random` is part of Python's
standard library.

## Features Implemented

- 18-question question bank covering core Python concepts
- Random question order each round (10 questions per round)
- Multiple choice format (A/B/C/D) with input validation
- Instant feedback (correct/incorrect) after each answer
- Final score, percentage, and letter grade (A–F) with a remark
- High score saved to `highscore.txt` and loaded automatically on restart
- Play again option without restarting the program

## Project Structure

```
CloudExify-Project-3/
├── quiz_game.py            # Main application
├── highscore.txt           # Auto-created high score file
├── README.md
└── Screenshots/
    ├── Main_Menu.png
    ├── Answering_Questions.png
    ├── Final_Questions.png
    ├── Round_Result.png
    ├── Second_Round.png
    └── Perfect_Score.png
```

## Sample Usage

```
1. Press Enter to begin
2. Answer each question with A, B, C, or D
3. Get instant feedback after every answer
4. See final score, percentage, and grade
5. Beat the high score for a special message
6. Choose to play again or exit
```

## Screenshots

See the `Screenshots/` folder for the full walkthrough:
- **Main_Menu.png** — round start screen showing question count and current high score
- **Answering_Questions.png** — answering the first two questions with feedback
- **Final_Questions.png** — the final two questions of a round
- **Round_Result.png** — end-of-round results (score, percentage, grade)
- **Second_Round.png** — starting a second round after choosing "play again"
- **Perfect_Score.png** — a perfect 10/10 round setting a new high score

## Notes

This project was built as part of Month 2 of the CloudExify Python
Internship 2026. The code was written independently, applying the
concepts introduced in the project guide (the `random` module, list
shuffling, functions, file handling, and score tracking).