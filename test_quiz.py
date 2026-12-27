"""Tests for quiz.py. Run with: python -m pytest -q"""
import io

import pytest

import quiz

QUESTIONS = [
    {"id": "a", "domain": "One", "question": "First?", "options": ["w", "x", "y", "z"], "answer": 1, "explanation": "Because x.", "sources": []},
    {"id": "b", "domain": "One", "question": "Second?", "options": ["w", "x", "y", "z"], "answer": 0, "explanation": "Because w.", "sources": []},
    {"id": "c", "domain": "Two", "question": "Third?", "options": ["w", "x", "y", "z"], "answer": 3, "explanation": "Because z.", "sources": []},
]


def test_score_counts_right_wrong_and_skipped():
    result = quiz.score(QUESTIONS, {"a": 1, "b": 2})
    assert (result["answered"], result["correct"], result["total"]) == (2, 1, 3)
    assert result["domains"] == [
        {"name": "One", "answered": 2, "correct": 1, "total": 2},
        {"name": "Two", "answered": 0, "correct": 0, "total": 1},
    ]


@pytest.mark.parametrize("text, expected", [("b", 1), (" C ", 2), ("A", 0), ("d", 3)])
def test_parse_answer_reads_a_letter(text, expected):
    assert quiz.parse_answer(text, 4) == expected


@pytest.mark.parametrize("text", ["", "Z", "1", "ab", "e", "?"])
def test_parse_answer_rejects_everything_else(text):
    assert quiz.parse_answer(text, 4) is None


def test_unknown_exam_names_the_ones_that_exist():
    with pytest.raises(SystemExit) as error:
        quiz.load("no-such-exam")
    for slug in quiz.slugs():
        assert slug in str(error.value)


def test_every_exam_loads_and_every_answer_is_one_of_its_options():
    assert len(quiz.slugs()) >= 4
    for slug in quiz.slugs():
        exam = quiz.load(slug)
        assert exam["questions"], slug
        ids = [q["id"] for q in exam["questions"]]
        assert len(ids) == len(set(ids)), slug
        for q in exam["questions"]:
            assert 0 <= q["answer"] < len(q["options"]), slug + " " + q["id"]
            assert q["explanation"].strip(), slug + " " + q["id"]


def test_a_full_run_asks_again_after_a_bad_answer_and_reports_the_score():
    typed = io.StringIO("9\nb\n\nd\n")  # a bad answer, then right, skipped, right
    out = io.StringIO()
    result = quiz.run({"exam": {"name": "Fixture"}, "questions": QUESTIONS}, read=typed.readline, out=out)
    assert (result["answered"], result["correct"]) == (2, 2)
    printed = out.getvalue()
    assert "Type a letter from A to D" in printed
    assert "2 of 3" in printed
    assert "Because w." in printed  # the skipped question is explained
    assert "Because x." not in printed  # a right answer is not


def test_running_out_of_input_ends_the_quiz_instead_of_looping():
    out = io.StringIO()
    result = quiz.run({"exam": {"name": "Fixture"}, "questions": QUESTIONS}, read=io.StringIO("b\n").readline, out=out)
    assert (result["answered"], result["correct"], result["total"]) == (1, 1, 3)


def test_limit_and_shuffle_pick_questions_without_changing_the_exam():
    exam = {"exam": {"name": "Fixture"}, "questions": QUESTIONS}
    picked = quiz.pick(exam, limit=2, shuffle=True, seed=7)
    assert len(picked["questions"]) == 2
    assert len(exam["questions"]) == 3
    assert {q["id"] for q in picked["questions"]} <= {"a", "b", "c"}
    assert quiz.pick(exam, limit=0, shuffle=False)["questions"] == QUESTIONS
