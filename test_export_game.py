import json
import re
import unittest

from export_game import TEMPLATE_PATH, build_pack, render_html
from questions import QUESTIONS


class ExportGameTests(unittest.TestCase):
    def test_index_template_builds_a_pages_entry_with_current_questions(self):
        self.assertEqual(TEMPLATE_PATH.name, "index.html")
        pack = build_pack(QUESTIONS)
        template = TEMPLATE_PATH.read_text(encoding="utf-8")

        html = render_html(template, pack)
        match = re.search(
            r'<script id="embedded-pack" type="application/json">(.*?)</script>',
            html,
            re.DOTALL,
        )

        self.assertIsNotNone(match)
        self.assertEqual(json.loads(match.group(1)), pack)

    def test_python_questions_and_points_are_in_exported_pack(self):
        pack = build_pack(QUESTIONS)

        self.assertEqual(pack["seconds"], 60)
        self.assertEqual(len(pack["questions"]), len(QUESTIONS))
        self.assertEqual(
            pack["description"],
            "A holiday trivia game where you get more points the rarer your answer is to the prompt. Based off of Krillion.io",
        )
        self.assertEqual(
            [question["prompt"] for question in pack["questions"]],
            [question["question"] for question in QUESTIONS],
        )
        self.assertEqual(
            sorted(category["points"] for category in pack["categories"]),
            [10, 15, 30, 60, 85, 100],
        )
        first_question_answers = {
            answer["text"]: answer["category"]
            for answer in pack["questions"][0]["answers"]
        }
        self.assertEqual(
            first_question_answers,
            {
                "Dasher": "christmas-tree",
                "Dancer": "christmas-tree",
                "Prancer": "christmas-wreath",
                "Vixen": "christmas-tree-topper",
                "Comet": "christmas-candle",
                "Cupid": "one-in-a-rudolph",
                "Donner": "christmas-wreath",
                "Blitzen": "christmas-candle",
                "Rudolph": "santa",
            },
        )
        category_ids = {category["id"] for category in pack["categories"]}
        for question in pack["questions"]:
            self.assertEqual(
                {answer["category"] for answer in question["answers"]},
                category_ids,
            )
        self.assertIn(
            "1939",
            next(
                category["message"]
                for category in pack["categories"]
                if category["id"] == "one-in-a-rudolph"
            ),
        )

    def test_exports_per_answer_message_for_answer_categories(self):
        question = {
            "id": 1,
            "question": "Name one of Santa's reindeer",
            "points": 10,
            "answers": ["Cupid"],
            "answer_categories": {"one-in-a-rudolph": ["Cupid"]},
            "answer_messages": {"Cupid": "A custom Cupid fact."},
        }

        pack = build_pack([question])

        self.assertEqual(
            pack["questions"][0]["answers"][0]["message"],
            "A custom Cupid fact.",
        )

    def test_rejects_answer_assigned_to_unknown_category(self):
        question = {
            "id": 1,
            "question": "Name one of Santa's reindeer",
            "points": 10,
            "answers": ["Rudolph"],
            "answer_categories": {"unknown": ["Rudolph"]},
        }

        with self.assertRaisesRegex(ValueError, "unknown answer category"):
            build_pack([question])

    def test_rejects_question_types_the_offline_game_cannot_match(self):
        with self.assertRaisesRegex(ValueError, "supports text and person"):
            build_pack(
                [
                    {
                        "id": 1,
                        "question": "Name two reindeer",
                        "points": 100,
                        "answers": ["Dasher", "Dancer"],
                        "type": "list",
                    }
                ]
            )

    def test_expands_python_answer_shorthand_into_html_aliases(self):
        pack = build_pack(
            [
                {
                    "id": 1,
                    "question": "Who delivers presents?",
                    "points": 100,
                    "answers": ["Santa / Father Christmas"],
                }
            ]
        )

        answer = pack["questions"][0]["answers"][0]
        self.assertEqual(answer["text"], "Santa")
        self.assertIn("Father Christmas", answer["aliases"])

    def test_embeds_json_without_allowing_a_script_terminator(self):
        pack = build_pack(
            [
                {
                    "id": 1,
                    "question": "A safe </script><script>alert(1)</script> prompt",
                    "points": 100,
                    "answers": ["A safe answer"],
                }
            ]
        )
        template = '<script id="embedded-pack" type="application/json">null</script>'

        html = render_html(template, pack)

        embedded = html.split(">", 1)[1].split("</script>", 1)[0]
        self.assertNotIn("</script><script>", embedded)
        self.assertEqual(json.loads(embedded), pack)

    def test_requires_exactly_one_template_placeholder(self):
        with self.assertRaisesRegex(ValueError, "exactly one"):
            render_html("<html></html>", {})


if __name__ == "__main__":
    unittest.main()
