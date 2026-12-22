"""Build a self-contained, offline HTML game from the Python question bank."""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from pathlib import Path
from typing import Any

from answer_matcher import expand_answer_variants, validate_questions
from questions import ANSWER_CATEGORIES, DEFAULT_ANSWER_CATEGORY, QUESTIONS


ROOT = Path(__file__).resolve().parent
TEMPLATE_PATH = ROOT / "Deep-Dive.html"
DEFAULT_OUTPUT_PATH = ROOT / "Christmas-Krillion.html"
EMBEDDED_PACK = re.compile(
    r'(<script id="embedded-pack" type="application/json">)'
    r"[\s\S]*?(</script>)"
)
CATEGORY_COLORS = (
    "#79cfdf",
    "#ffb16b",
    "#6af0bb",
    "#c49aff",
    "#ff5896",
    "#8dc8e5",
)


def _normalized(value: str) -> str:
    return " ".join(unicodedata.normalize("NFKC", value).casefold().split())


def build_pack(
    questions: list[dict[str, Any]],
    *,
    title: str = "Christmas Krillion",
    seconds: int = 30,
) -> dict[str, Any]:
    """Convert supported Python questions into the offline game's pack format."""
    if not isinstance(title, str) or not title.strip() or len(title) > 120:
        raise ValueError("The game title must contain 1–120 characters.")
    if type(seconds) is not int or not 5 <= seconds <= 180:
        raise ValueError("The time limit must be a whole number from 5 to 180 seconds.")
    if not questions:
        raise ValueError("The Python question bank is empty.")
    if len(questions) > 100:
        raise ValueError("The offline game supports at most 100 questions.")

    warnings = validate_questions(questions)
    if warnings:
        raise ValueError("Fix question-bank warnings before exporting:\n- " + "\n- ".join(warnings))

    if any(type(q.get("points")) is not int for q in questions):
        raise ValueError("Every question must have a whole-number point value.")
    points = sorted({q["points"] for q in questions})
    if any(type(value) is not int or not 0 <= value <= 10_000 for value in points):
        raise ValueError("Question points must be whole numbers from 0 to 10,000.")

    has_answer_categories = any("answer_categories" in q for q in questions)
    if has_answer_categories:
        category_ids = set()
        category_names = set()
        categories = []
        for index, category in enumerate(ANSWER_CATEGORIES):
            category_id = category.get("id")
            name = category.get("name")
            category_points = category.get("points")
            message = category.get("message", "")
            if not isinstance(category_id, str) or not re.fullmatch(
                r"[a-zA-Z0-9_-]{1,80}", category_id
            ) or category_id in category_ids:
                raise ValueError("Answer category IDs must be unique valid identifiers.")
            if (
                not isinstance(name, str)
                or not name.strip()
                or len(name) > 60
                or _normalized(name) in category_names
            ):
                raise ValueError("Answer category names must be unique and contain 1–60 characters.")
            if type(category_points) is not int or not 0 <= category_points <= 10_000:
                raise ValueError("Answer category points must be whole numbers from 0 to 10,000.")
            if not isinstance(message, str) or len(message) > 160:
                raise ValueError("Answer category messages must be text up to 160 characters.")
            category_ids.add(category_id)
            category_names.add(_normalized(name))
            categories.append(
                {
                    "id": category_id,
                    "name": name.strip(),
                    "points": category_points,
                    "color": CATEGORY_COLORS[index % len(CATEGORY_COLORS)],
                    "message": message.strip(),
                }
            )
        if DEFAULT_ANSWER_CATEGORY not in category_ids:
            raise ValueError("The default answer category must match a defined category ID.")
    else:
        categories = [
            {
                "id": f"points-{value}",
                "name": f"{value} points",
                "points": value,
                "color": CATEGORY_COLORS[index % len(CATEGORY_COLORS)],
            }
            for index, value in enumerate(points)
        ]

    converted_questions = []
    for question in questions:
        qid = question.get("id", "?")
        prompt = question.get("question")
        if not isinstance(prompt, str) or not prompt.strip() or len(prompt) > 500:
            raise ValueError(f"Question {qid}: prompt must contain 1–500 characters.")
        kind = question.get("type", "text")
        if kind not in ("text", "person"):
            raise ValueError(
                f"Question {qid}: standalone export currently supports text and person questions."
            )
        if question.get("strict") or question.get("distractors") or question.get("tolerance") or question.get("tolerance_pct"):
            raise ValueError(
                f"Question {qid}: strict matching, distractors, and numeric tolerances "
                "cannot be represented by the offline game."
            )

        raw_answers = question.get("answers")
        if not isinstance(raw_answers, list) or not 1 <= len(raw_answers) <= 1000:
            raise ValueError(f"Question {qid}: include 1–1,000 answers.")
        if any(not isinstance(answer, str) for answer in raw_answers):
            raise ValueError(f"Question {qid}: standalone answers must be strings.")

        answer_category_by_text = {}
        if has_answer_categories:
            raw_categories = question.get("answer_categories", {})
            if not isinstance(raw_categories, dict):
                raise ValueError(f"Question {qid}: answer_categories must map category IDs to answers.")
            valid_category_ids = {category["id"] for category in categories}
            for category_id, category_answers in raw_categories.items():
                if category_id not in valid_category_ids:
                    raise ValueError(f"Question {qid}: unknown answer category {category_id!r}.")
                if not isinstance(category_answers, list) or any(
                    not isinstance(answer, str) for answer in category_answers
                ):
                    raise ValueError(f"Question {qid}: category answers must be lists of strings.")
                for answer in category_answers:
                    if answer not in raw_answers:
                        raise ValueError(
                            f"Question {qid}: categorized answer {answer!r} is not in answers."
                        )
                    if answer in answer_category_by_text:
                        raise ValueError(
                            f"Question {qid}: answer {answer!r} is assigned to multiple categories."
                        )
                    answer_category_by_text[answer] = category_id

        raw_answer_messages = question.get("answer_messages", {})
        if not isinstance(raw_answer_messages, dict):
            raise ValueError(f"Question {qid}: answer_messages must map answer text to messages.")
        answer_messages = {}
        for answer, message in raw_answer_messages.items():
            if answer not in raw_answers:
                raise ValueError(
                    f"Question {qid}: message answer {answer!r} is not in answers."
                )
            if not isinstance(message, str) or len(message.strip()) > 160:
                raise ValueError(
                    f"Question {qid}: answer messages must be text up to 160 characters."
                )
            answer_messages[answer] = message.strip()

        accepted = []
        seen = set()
        for raw_answer in raw_answers:
            variants = expand_answer_variants(raw_answer, kind)
            if not variants:
                raise ValueError(f"Question {qid}: answer {raw_answer!r} has no usable variants.")
            text = variants[0].strip()
            aliases = []
            alias_keys = set()
            for variant in variants[1:]:
                variant = variant.strip()
                key = _normalized(variant)
                if key and key != _normalized(text) and key not in alias_keys:
                    aliases.append(variant)
                    alias_keys.add(key)
            for value in (text, *aliases):
                key = _normalized(value)
                if not key or key in seen:
                    raise ValueError(
                        f"Question {qid}: answers contain an empty or duplicate spelling: {value!r}."
                    )
                seen.add(key)
            accepted.append(
                {
                    "text": text,
                    "category": (
                        answer_category_by_text.get(raw_answer, DEFAULT_ANSWER_CATEGORY)
                        if has_answer_categories
                        else f"points-{question['points']}"
                    ),
                    "aliases": aliases,
                    "message": answer_messages.get(raw_answer, ""),
                }
            )

        converted_questions.append(
            {
                "prompt": prompt.strip(),
                "answers": accepted,
            }
        )

    return {
        "format": "deep-dive",
        "version": 2,
        "title": title.strip(),
        "description": "A holiday trivia game where you get more points the rarer your answer is to the prompt. Based off of Krillion.io",
        "seconds": seconds,
        "categories": categories,
        "questions": converted_questions,
    }


def render_html(template: str, pack: dict[str, Any]) -> str:
    """Embed a game pack safely in the standalone HTML template."""
    matches = list(EMBEDDED_PACK.finditer(template))
    if len(matches) != 1:
        raise ValueError("Expected exactly one embedded-pack placeholder in the HTML template.")
    payload = json.dumps(pack, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return EMBEDDED_PACK.sub(lambda match: match.group(1) + payload + match.group(2), template)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Export the Python question bank as a single-file offline HTML game."
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="output HTML path (default: Christmas-Krillion.html)",
    )
    args = parser.parse_args()

    pack = build_pack(QUESTIONS)
    html = render_html(TEMPLATE_PATH.read_text(encoding="utf-8"), pack)
    args.output.write_text(html, encoding="utf-8")
    print(f"Created {args.output.resolve()}")
    print("Share this HTML file; players can open it offline without Python or a server.")


if __name__ == "__main__":
    main()
