# Christmas Krillion

The Python question bank is the source of truth for the included trivia game. Build a single-file HTML version with:

```sh
python3 export_game.py
```

This creates `Christmas-Krillion.html`. Send that file to players; they can open it in a desktop browser and play offline. They do not need Python, an account, or a running server. To update the shared game, edit `questions.py` and run the export command again. You can also use the HTML game's editor and **Share Game → Download Portable HTML** to send a customized game.

For answer-based scoring tiers, define the shared tiers in `ANSWER_CATEGORIES` and assign answers in a question's `answer_categories` mapping, keyed by category ID. Answers without an explicit assignment use `DEFAULT_ANSWER_CATEGORY`.

Portable HTML exports include the editor and remain editable after sharing. Accepted answers and aliases are hidden in the editor until **Show answers** is selected.

The offline export carries the questions, explicit accepted-answer variants, and point values from Python. Since a browser cannot execute this repository's Python matcher from a standalone file, answer checking in the exported HTML uses the game's built-in JavaScript matching (exact answers/aliases with typo suggestions). The exporter rejects question types or grading options it cannot faithfully represent rather than silently dropping them.

## GitHub Pages

GitHub Pages hosts the static browser game. It cannot run `main.py`, `uvicorn`, or the
FastAPI server.

The Pages workflow:

1. Runs `test_export_game.py`.
2. Imports `questions.py` and `answer_matcher.py` through `export_game.py`.
3. Embeds the question bank into `Deep-Dive.html`.
4. Writes the result to `index.html` for the Pages entry point.

After pushing to `main`, open **Repository Settings → Pages** and set **Source** to
**GitHub Actions**. The workflow deploys the generated `index.html` at the repository's
Pages URL.

For a live Pages game, edit `questions.py`, commit and push it, and let the workflow
rebuild the site. The standalone `Christmas-Krillion.html` is an optional portable copy;
it is not needed for GitHub Pages.

## Optional API

The FastAPI backend is separate from the shareable HTML. To run it locally:

```sh
python3 -m pip install -r requirements.txt
uvicorn main:app --reload
```

It exposes JSON question, answer-checking, and score endpoints for a hosted/client-server version of the game. Restarting the process clears scores.
