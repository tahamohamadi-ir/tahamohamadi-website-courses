"""Regression cases for canonical grading data."""
import unittest

from lmdkit import Block, Report, check_quiz_answers, quiz_answer_error


class QuizAnswerTests(unittest.TestCase):
    def test_bad_keys(self):
        for question in (
            {"type": "numeric", "answer": "undefined"},
            {"type": "numeric", "answer": "-0.5"},
            {"type": "numeric", "answer": float("inf")},
            {"type": "tf", "answer": 1},
            {"type": "mcq", "choices": ["A"], "answer": 1},
            {"type": "multi", "choices": ["A", "B"], "answer": [0, 0]},
            {"type": "matrix", "answer": [[1, 2], [3]]},
            {"type": "order", "items": ["A", "B"], "answer": [1, 1]},
            {"type": "match", "left": ["A", "B"], "right": ["C", "D"],
             "answer": [[0, 0], [0, 1]]},
            {"type": "vector"},
        ):
            with self.subTest(question=question):
                self.assertIsNotNone(quiz_answer_error(question))

    def test_valid_keys(self):
        for question in (
            {"type": "numeric", "answer": 0.5},
            {"type": "tf", "answer": False},
            {"type": "mcq", "choices": ["A", "B"], "answer": 0},
            {"type": "vector", "answer": [0, -4]},
            {"type": "fill", "tex": r"x=\square", "answer": [2]},
            {"type": "text", "model_answer": "reasoned response"},
        ):
            with self.subTest(question=question):
                self.assertIsNone(quiz_answer_error(question))

    def test_fence_reports_question_id(self):
        block = Block("fa", 10, {}, ["\x60\x60\x60quiz", "id: bad-key", "type: numeric",
                                     "answer: undefined", "\x60\x60\x60"], 16)
        rep = Report()
        check_quiz_answers(block, "chapter.lmd", rep)
        self.assertEqual(len(rep.errors), 1)
        self.assertIn("chapter.lmd:16: bad-key", rep.errors[0])
