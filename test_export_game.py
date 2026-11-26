import json
import unittest

from export_game import build_pack, render_html
from questions import QUESTIONS


class ExportGameTests(unittest.TestCase):
    def test_python_questions_and_points_are_in_exported_pack(self):
        pack = build_pack(QUESTIONS)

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
            sorted({question["points"] for question in QUESTIONS}),
        )
        self.assertIn("Father Christmas", [
            answer["text"] for answer in pack["questions"][0]["answers"]
        ])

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
