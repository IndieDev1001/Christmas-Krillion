# Christmas Krillion

`index.html` is the browser game and the HTML template used by the build. The Python
question bank in `questions.py` is the source of truth for questions and answers.

To refresh the local `index.html` after editing the question bank:

```sh
python3 export_game.py
```

The exporter reads `index.html`, validates and expands the answers using
`answer_matcher.py`, then embeds the current question data back into `index.html`.
The generated page is self-contained and can also be played offline.
The question bank exports with 60 seconds per question; custom games can change the
time limit in the editor.

For answer-based scoring tiers, define the shared tiers in `ANSWER_CATEGORIES` and assign answers in a question's `answer_categories` mapping, keyed by category ID. Answers without an explicit assignment use `DEFAULT_ANSWER_CATEGORY`.

The game includes its own editor and **Share Game → Download Portable HTML** option.
Accepted answers and aliases are hidden in the editor until **Show answers** is selected.

The exported HTML carries the questions, explicit accepted-answer variants, and point
values from Python. Browsers cannot execute this repository's Python matcher, so the
game checks answers with its built-in JavaScript matching. The exporter rejects
question types or grading options it cannot faithfully represent rather than silently
dropping them.

## GitHub Pages

GitHub Pages hosts the static browser game; it does not run Python at request time.

On each push to `main`, the Pages workflow:

1. Runs the tests in `test_export_game.py`.
2. Runs `export_game.py`, which imports `questions.py` and `answer_matcher.py`.
3. Uses the repository's `index.html` as the template and writes the built page to
   `_site/index.html`.
4. Deploys `_site` to GitHub Pages.

After pushing to `main`, open **Repository Settings → Pages** and set **Source** to
**GitHub Actions**. The workflow deploys the generated `index.html` at the repository
Pages URL.

Edit `questions.py`, commit, and push to `main`; the workflow rebuilds and publishes the
site. The deployed page uses the built-in browser matcher, not a Python web server.
