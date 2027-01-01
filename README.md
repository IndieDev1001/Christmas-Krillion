# Christmas Krillion

A holiday trivia game where the rarer your answer, the more points you get. Every prompt
has many correct answers ("Name a Christmas song"), and the goal is to find one that other
people wouldn't think of.

The game is a single, self-contained HTML file that runs in the browser and works offline.
Its questions are written in Python and embedded into the page by a small build script.

Inspired by [Krillion.io](https://krillion.io). This is an independent project, not
affiliated with its creator.

## How to play

Open `index.html` in a browser. There is nothing to install.

1. Each prompt appears with a 3-second countdown, then you have 60 seconds to answer.
2. Type one answer. If it isn't on the list, keep trying until time runs out, or skip.
3. An accepted answer ends the round and scores the points for its tier.
4. Each point sinks you 10 meters. After the last prompt you see your total depth and can
   browse every accepted answer.

| Tier | Points |
| --- | ---: |
| Santa | 10 |
| Christmas Tree | 15 |
| Christmas Wreath | 30 |
| Christmas Candle | 60 |
| Christmas Tree Topper | 85 |
| One in a Rudolph | 100 |

Tiers are assigned by hand in the question bank, not calculated from player data.

## How it works

```text
questions.py ──> export_game.py ──> index.html
                      ▲
              answer_matcher.py
        (validates and expands answers)
```

| File | Purpose |
| --- | --- |
| `questions.py` | Source of truth for questions, answers, and tiers. **Contains spoilers.** |
| `answer_matcher.py` | Checks the question bank and expands answers into alternate spellings |
| `export_game.py` | Converts the questions to JSON and embeds them in the page |
| `index.html` | The game itself, and also the template the exporter fills in |
| `test_export_game.py` | Tests for the export process |
| `.github/workflows/pages.yml` | Tests, builds, and deploys the site |

The exporter replaces only the contents of the `embedded-pack` script tag in `index.html`.
Gameplay, styling, and artwork are edited directly in that file.

### Answer checking

Python runs only at build time. During play, JavaScript in the page checks each guess:

1. **Exact match:** capitalization and extra spaces are ignored. Accepted immediately.
2. **One word of a longer answer:** accepted if it fits only one answer. If it fits
   several, the player chooses.
3. **Likely typo:** up to two edits per word, for words of at least four letters. The clock
   pauses while the player confirms the suggestion.

`answer_matcher.py` also contains a more capable grader (numbers, dates, lists, phonetic
matching), but the browser game does not use it. The exporter stops with an error if a
question relies on a feature the browser cannot support.

## Editing questions

Add or change entries in `QUESTIONS` in `questions.py`:

```python
{
    "id": 21,
    "question": "Name a winter activity",
    "answers": ["Skiing", "Sledding / Sledging", "Ice skating"],
    "answer_categories": {
        "santa": ["Skiing"],
        "christmas-candle": ["Ice skating"],
    },
    "points": 10,
},
```

| Key | Notes |
| --- | --- |
| `id` | Must be unique |
| `question` | The prompt, up to 500 characters |
| `answers` | Every accepted answer. `/`, `\|`, or `;` adds alternate spellings; put spaces around `/` |
| `answer_categories` | Maps tier IDs to answers, written exactly as in `answers` |
| `points` | Required, but tier points are used for scoring when `answer_categories` is in use |
| `type` | Optional: `text` (default) or `person`, which also accepts shortened names |

Answers without a tier use `DEFAULT_ANSWER_CATEGORY`. Tier names, points, and messages are
defined in `ANSWER_CATEGORIES`. A game can have up to 100 questions.

Then rebuild the page and run the tests:

```sh
python3 export_game.py
python3 -m unittest -v
```

Only the Python standard library is needed. To build without overwriting `index.html`, use
`python3 export_game.py -o _site/index.html`.

The tests expect every question to use all six tiers, so the shortened example above would
fail until it has an answer in each. They also check the tier point values and the answers
to question 1, so update `test_export_game.py` if you change those.

## Built-in editor

The page also contains a game editor and a **Download Portable HTML** option for sharing
custom games. Their buttons are currently hidden on the home screen. To show them, remove
the `hidden` attribute from the two `management-tools` elements in the `home()` function in
`index.html`.

Changes made in the editor stay in the browser or the downloaded copy. They do not update
`questions.py`.

## Deployment

Every push to `main` runs the GitHub Actions workflow, which runs the tests, builds
`_site/index.html` from the current question bank, and deploys it to GitHub Pages. If a
test fails, nothing is deployed. The workflow can also be started manually.

For first-time setup, open **Settings → Pages** in the repository and set **Source** to
**GitHub Actions**.

The deployed site is always built from `questions.py`, but the committed `index.html`
changes only when you run the exporter. Rebuild it before committing to keep them in sync.
