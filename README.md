# Datheon_Python_Internship
Python internship tasks for Datheon: Hangman console game and more, with documented code and README.
# Datheon Python Internship
## Tasks Completed
- Task 1: Hangman Word Guessing Game (Console)
- Task 4: Rule-Based Interactive Terminal Assistant / Chatbot

## Task 1: Hangman Word Guessing Game (Console)

A terminal-based Hangman game written in Python 3 using only the standard library.

### Features
- Random word selection from a word list (with a built-in backup list)
- ASCII gallows art that updates with each wrong guess
- 6 attempts per game
- Input validation (single letters only)
- No penalty for repeated guesses
- Win/lose screens and a play-again option

### How to Run
```
python hangman.py
```
Keep `words.txt` in the same folder as `hangman.py`.

### Screenshots
![Win](win.png)
![Lose](lose.png)

### What I Learned
Modular functions, string handling, sets, loops and input validation.
---

## Task 4: Rule-Based Interactive Terminal Assistant / Chatbot

A rule-based customer support chatbot for a sample business (TechNest), built with Python 3 using only the standard library (`re` and `json`).

### Features
- Keyword and regex-based intent recognition
- Multi-intent handling (e.g. "What are your hours and do you deliver?")
- FAQ data loaded from a JSON file (`faqs.json`)
- Input normalization (lowercase, whitespace and punctuation cleanup)
- Conversation stages: greeting, intent identification, resolution, exit
- Remembers the last topic, so "tell me more" gives extra details
- Order number detection using regex
- Fallback responses for unrecognized queries
- Clean exit with `bye`, `exit` or `quit`

### How to Run
```
python chatbot.py
```
Keep `faqs.json` in the same folder as `chatbot.py`.

### Screenshot
![Chatbot demo](chatbot_demo.png)

### What I Learned
Regular expressions, JSON handling, dictionaries, state management and error handling.
