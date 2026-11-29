# Christmas Krillion

The Python question bank is the source of truth for the included trivia game. Build a single-file HTML version with:

```sh
python3 export_game.py
```

This creates `Christmas-Krillion.html`. Send that file to players; they can open it in a desktop browser and play offline. They do not need Python, an account, or a running server. To update the shared game, edit `questions.py` and run the export command again. You can also use the HTML game's editor and **Share Game → Download Portable HTML** to send a customized game.

For answer-based scoring tiers, define the shared tiers in `ANSWER_CATEGORIES` and assign answers in a question's `answer_categories` mapping, keyed by category ID. Answers without an explicit assignment use `DEFAULT_ANSWER_CATEGORY`.

Portable HTML exports include the editor and remain editable after sharing. Accepted answers and aliases are hidden in the editor until **Show answers** is selected.

The offline export carries the questions, explicit accepted-answer variants, and point values from Python. Since a browser cannot execute this repository's Python matcher from a standalone file, answer checking in the exported HTML uses the game's built-in JavaScript matching (exact answers/aliases with typo suggestions). The exporter rejects question types or grading options it cannot faithfully represent rather than silently dropping them.

## Optional API

The FastAPI backend is separate from the shareable HTML. To run it locally:

```sh
python3 -m pip install -r requirements.txt
uvicorn main:app --reload
```

It exposes JSON question, answer-checking, and score endpoints for a hosted/client-server version of the game. Restarting the process clears scores.
