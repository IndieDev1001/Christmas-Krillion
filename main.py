# To run this game, open a terminal and run "ls", followed by "python3 export_game.py"
# Then, open up Christmas-Krillion.html

#To-Do:
#Make sure that the Github Pages website actually reads every file, including html, python, and any other files
#Assign a rarity to each question, or make it algorithmic: The first 10% answers listed are in tier 1, then the next 20% in tier 2, etc...
#Go through every question and actually make sure the answers make sense

import os
import random

from fastapi import FastAPI, HTTPException, Query

from questions import ANSWER_CATEGORIES, DEFAULT_ANSWER_CATEGORY, QUESTIONS
from answer_matcher import grade_question, validate_questions

app = FastAPI(title="Christmas Krillion")

MAX_ATTEMPTS = 5  # wrong guesses allowed per player per question
ANSWER_CATEGORY_POINTS = {
    category["id"]: category["points"] for category in ANSWER_CATEGORIES
}

# Temporary storage. Everything resets whenever the server restarts.
PLAYER_SCORES: dict[str, int] = {}
PLAYER_SOLVED: dict[str, set[int]] = {}
PLAYER_ATTEMPTS: dict[tuple[str, int], int] = {}

# Print any problems with your question file as soon as the server starts
# (duplicate ids, answers that don't match themselves, bad distractors...).
for _warning in validate_questions(QUESTIONS):
    print(f"[questions] {_warning}")


# Remove answer keys before sending questions to players.
def public_question(question):
    answer_categories = question.get("answer_categories")
    points = question["points"]
    if answer_categories is not None:
        assigned_answers = {
            answer
            for answers in answer_categories.values()
            for answer in answers
        }
        possible_points = [
            ANSWER_CATEGORY_POINTS[category_id]
            for category_id, answers in answer_categories.items()
            if answers
        ]
        if len(assigned_answers) < len(question["answers"]):
            possible_points.append(ANSWER_CATEGORY_POINTS[DEFAULT_ANSWER_CATEGORY])
        points = max(possible_points, default=ANSWER_CATEGORY_POINTS[DEFAULT_ANSWER_CATEGORY])

    data = {
        "id": question["id"],
        "question": question["question"],
        "points": points,
    }
    # Safe extras the frontend can use ("Name 3 reindeer", number keypad, date picker...)
    for key in ("type", "needed", "ordered"):
        if key in question:
            data[key] = question[key]
    return data


def find_question(question_id: int):
    return next((q for q in QUESTIONS if q["id"] == question_id), None)


def points_for_answer(question, matched):
    answer_categories = question.get("answer_categories")
    if answer_categories is None:
        return question["points"]
    category_id = next(
        (
            category_id
            for category_id, answers in answer_categories.items()
            if matched in answers
        ),
        DEFAULT_ANSWER_CATEGORY,
    )
    return ANSWER_CATEGORY_POINTS[category_id]


@app.get("/")
def home():
    return {"message": "Christmas Krillion backend is running!", "status": "online"}


@app.get("/questions")
def get_questions():
    return [public_question(q) for q in QUESTIONS]


# This must stay ABOVE /questions/{question_id}; otherwise FastAPI tries to
# read "random" as a number and returns a 422.
@app.get("/questions/random")
def get_random_question():
    if not QUESTIONS:
        raise HTTPException(status_code=404, detail="No questions available")
    return public_question(random.choice(QUESTIONS))


@app.get("/questions/{question_id}")
def get_question(question_id: int):
    question = find_question(question_id)
    if question is None:
        raise HTTPException(status_code=404, detail="Question not found")
    return public_question(question)


# Check an answer and award points.
@app.get("/check-answer")
def check_answer(
    question_id: int,
    answer: str = Query(min_length=1, max_length=300),
    player_id: str = Query(default="default", min_length=1, max_length=50),
):
    question = find_question(question_id)
    if question is None:
        raise HTTPException(status_code=404, detail="Question not found")

    if not answer.strip():
        raise HTTPException(status_code=400, detail="Answer cannot be empty")

    solved = PLAYER_SOLVED.setdefault(player_id, set())
    PLAYER_SCORES.setdefault(player_id, 0)

    # No farming points by re-submitting a correct answer.
    if question_id in solved:
        return {
            "question": question["question"],
            "your_answer": answer,
            "correct": True,
            "verdict": "already_solved",
            "hint": "",
            "points_earned": 0,
            "total_score": PLAYER_SCORES[player_id],
            "message": "You already got this one!",
        }

    attempt_key = (player_id, question_id)
    if PLAYER_ATTEMPTS.get(attempt_key, 0) >= MAX_ATTEMPTS:
        raise HTTPException(status_code=429, detail="Out of attempts for this question")

    result = grade_question(answer, question)

    points_earned = 0
    if result.correct:
        points_earned = points_for_answer(question, result.matched)
        PLAYER_SCORES[player_id] += points_earned
        solved.add(question_id)
    else:
        PLAYER_ATTEMPTS[attempt_key] = PLAYER_ATTEMPTS.get(attempt_key, 0) + 1

    messages = {"correct": "Correct!", "close": "Close!", "incorrect": "Incorrect!"}

    return {
        "question": question["question"],
        "your_answer": answer,
        "correct": result.correct,
        "verdict": result.verdict,       # "correct" | "close" | "incorrect"
        "hint": result.hint,
        "points_earned": points_earned,
        "total_score": PLAYER_SCORES[player_id],
        "message": messages[result.verdict],
    }


# Developer-only: see exactly how an answer is graded while you tune questions.
# Off by default because it reveals which answer matched. Start the server with
#   KRILLION_DEBUG=1 uvicorn main:app --reload
if os.getenv("KRILLION_DEBUG") == "1":

    @app.get("/debug/grade")
    def debug_grade(question_id: int, answer: str):
        question = find_question(question_id)
        if question is None:
            raise HTTPException(status_code=404, detail="Question not found")
        r = grade_question(answer, question)
        return {
            "verdict": r.verdict,
            "score": round(r.score, 3),
            "method": r.method,
            "matched": r.matched,
            "matched_count": r.matched_count,
            "needed": r.needed,
        }


@app.get("/scores/{player_id}")
def get_score(player_id: str):
    return {"player_id": player_id, "score": PLAYER_SCORES.get(player_id, 0)}


@app.post("/scores/{player_id}/reset")
def reset_score(player_id: str):
    PLAYER_SCORES[player_id] = 0
    PLAYER_SOLVED.pop(player_id, None)
    for key in [k for k in PLAYER_ATTEMPTS if k[0] == player_id]:
        del PLAYER_ATTEMPTS[key]
    return {"player_id": player_id, "score": 0, "message": "Score reset successfully!"}