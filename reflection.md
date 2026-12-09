# 💭 Reflection: Game Glitch Investigator

Answer each question in 3 to 5 sentences. Be specific and honest about what actually happened while you worked. This is about your process, not trying to sound perfect.

## 1. What was broken when you started?

- What did the game look like the first time you ran it?
- List at least two concrete bugs you noticed at the start  
  (for example: "the hints were backwards").

The game looked pretty simple when I first started it. Two concrete bugs I found were that #1, The hints were giving the wrong direction and they were backwards. #2 Would be the score failing to reset after starting a new game. running "pip install -r requirements.txt" Also failed. 
**Bug Reproduction Log**

Document at least 3 bugs you found. Add rows as needed.

| Input | Expected Behavior | Actual Behavior | Console Output / Error |
|Guess 50 |Hint saying go lower |Hint saying go higher|N/A|
| Press New game|History and Score reset |Nothing resets, old history and score stays | N/A|
| A number | Attemps go up by 1|Attempt goes up on the second input. |N/a |
|Input|score changing correctly| incorrect score|N/A|


---

## 2. How did you use AI as a teammate?

- Which AI tools did you use on this project (for example: ChatGPT, Gemini, Copilot)?
Copilot
- Give one example of an AI suggestion that was correct (including what the AI suggested and how you verified the result).
The AI said that the code labels a guess above the secret as too high, but then says "Go HIGHER", and for the guess below the secret, its programmed to produce an output saying "Go LOWER" which is completely backwards.

- Give one example of an AI suggestion you did not accept as written (including what the AI suggested, why you rejected or changed it, and how you verified your version). It does not have to be a suggestion that was wrong: over-engineered, out of scope, harder to read, or a poor fit for this codebase all count.

When I went to fix my second bug, there wasn't actually a bug, but the AI did it anyway.

---

## 3. Debugging and testing your fixes

- How did you decide whether a bug was really fixed?
Whether or not if gave me the correct output or not when i tested it, and if the problem actually was corrected.
- Describe at least one test you ran (manual or using pytest)  
  and what it showed you about your code.
  When putting in a guess, if the number was under the secret, it told me to go higher.
- Did AI help you design or understand any tests? How?
Pytests, yes. It told me the bugsI was missing. and also for my second test it made me realize that I was looking at the incorrect problem!

---

## 4. What did you learn about Streamlit and state?

- How would you explain Streamlit "reruns" and session state to a friend who has never used Streamlit?
What I learned about streamlit is that it can be very tricky, and I had to save my code before trying to play the game correctly again.

---

## 5. Looking ahead: your developer habits

- What is one habit or strategy from this project that you want to reuse in future labs or projects?
Paying attention to pytests, because even though I thought nothing was wrong with my code at one point- the pytests pointed it out.
  - This could be a testing habit, a prompting strategy, or a way you used Git.
- What is one thing you would do differently next time you work with AI on a coding task?
Make sure I am very specific, and ask the AI if it sees the bug that I do, because for one i was wrong.
- In one or two sentences, describe how this project changed the way you think about AI generated code.

I think AI generated code can be helpful, but it also has bugs of its own. It makes things easier and faster.