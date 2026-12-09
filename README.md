# 🎮 Game Glitch Investigator: The Impossible Guesser

## 🚨 The Situation

You asked an AI to build a simple "Number Guessing Game" using Streamlit.
It wrote the code, ran away, and now the game is unplayable. 

- You can't win.
- The hints lie to you.
- The secret number seems to have commitment issues.

## 🛠️ Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the broken app: `python -m streamlit run app.py`

## 🕵️‍♂️ Your Mission

1. **Play the game.** Open the "Developer Debug Info" tab in the app to see the secret number. Try to win.
2. **Find the State Bug.** Why does the secret number change every time you click "Submit"? Ask ChatGPT: *"How do I keep a variable from resetting in Streamlit when I click a button?"*
3. **Fix the Logic.** The hints ("Higher/Lower") are wrong. Fix them.
4. **Refactor & Test.** - Move the logic into `logic_utils.py`.
   - Run `pytest` in your terminal.
   - Keep fixing until all tests pass!

## 📝 Document Your Experience

Game Glitch Investigator is a Streamlit number guessing game where you pick a difficulty (Easy, Normal, or Hard), guess a secret number within a set range and attempt limit, get hints and score updates, and hit New Game to play again. While debugging it, I ran into flipped hints, even-turn string comparisons breaking guesses, attempts starting at 1 instead of 0, New Game not resetting old stats (score, history, status) or using the right difficulty range, weird scoring in update_score, and NotImplementedError stubs at the bottom of app.py overriding the real functions. To fix everything, I corrected the hint logic and kept the secret number an integer, started attempts at 0, made New Game properly reset the round using the current difficulty range, cleaned up the scoring and moved the helper functions into logic_utils.py (importing them into app.py and dropping the stubs), then tested it all with Streamlit and pytest.

## 📸 Demo Walkthrough

Describe your fixed game in numbered steps so a reader can follow along without watching a video:

1. Enter a guess of 25
2. game returns "Too High"
3. Enter a guess of 20-"Too Low"
4. Scores update correctly for each guess
5. If guessed correctly-- "Correct"
6. If user runs out of attempts--"Out of Attempts"

**Screenshot** *(optional)*: <!-- Insert a screenshot of your fixed, winning game here -->

## 🧪 Test Results

```
# Paste your pytest output here, e.g.:
# pytest tests/
# ========================= X passed in 0.XXs =========================
```

## 🚀 Stretch Features

- [ ] [If you choose to complete Challenge 4, describe the Enhanced UI changes here — a screenshot is optional]
