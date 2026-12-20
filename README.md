# Guess Who

A Guess Who board game in Python where you play against the computer, asking yes/no questions to find its mystery character.

![Gameplay](screenshots/gameScreen1.png)

## How to run

Requires Python 3. No extra packages needed.

```
python GuessWhoFinal.py
```

## What I built

- **A playable Guess Who game with a GUI**, built with Zelle's `graphics.py` (which runs on Tkinter). It has a welcome screen with instructions, a 15-character board with portraits, your mystery card, and a status box showing whose turn it is and what each side asked or answered.
- **A computer opponent.** It secretly picks its own mystery character and answers your questions truthfully. On its turn it asks you a random question, filters its list of remaining candidates based on your Yes/No answer, and makes its guess once 3 or fewer are left.
- **Nine yes/no questions** you can ask as clickable buttons: facial hair, hat, five hair colours, "does the name start with A?" and "does the name contain an I?"
- **A character data model**: a `Profile` class holding each character's name, hair colour, facial hair and hat, with a list of all 15 characters that both players' logic works from.
- **Board interaction**: clicking a character's button "knocks them down" (deactivates it). Clicking Done ends your turn, and you make your final guess by typing a name into a text box, which is checked case-insensitively.
- **A recursive bubble sort** that sorts the computer's candidate list by whichever attribute the current question is about.
- **An extended Button class**, adapted from Zelle's textbook version, with extra methods for colours, fonts, outlines and moving buttons.

## Notes

I built this in January 2022 as my final project for ICS4U (Grade 12 Computer Science), over about two weeks. Other files like `obj_sort.py`, `objmyst.py`, `sort.py` and `text_guess_who.py` are prototypes I used to work out the sorting and filtering logic in the terminal before moving it into the GUI.

`graphics.py` is John Zelle's graphics library, and `button.py` is based on the Button class from his textbook *Python Programming: An Introduction to Computer Science*.

**What I'd improve now:**

- **Smarter computer questions.** It picks randomly and can repeat a question. A better strategy is to pick the question that splits the remaining candidates closest to half.
- **Less repetition.** The question handling is a long chain of `if`/`elif` blocks, written once for "yes" and once for "no." Mapping each question to a single check function would cut that by a lot, and the 15 character buttons could be created in a loop.
- **Edge cases.** Closing the window mid-game raises an error. Clicking Done without asking a question crashes the turn. If a player answers inconsistently, the computer can end up with no candidates left.
- **Cleanup.** Remove the debug `print` statements, and rename `profile.py` so it doesn't shadow Python's built-in `profile` module.
