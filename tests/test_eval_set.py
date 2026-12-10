"""Checks on eval/questions.jsonl: well-formed, no duplicates, gold IDs in the corpus's format."""

import json
import pathlib
import re

import pytest

ROOT = pathlib.Path(__file__).parents[1]
QUESTIONS = [json.loads(line) for line in (ROOT / "eval/questions.jsonl").read_text(encoding="utf-8").splitlines()]
LAWS = {"BMG", "AufenthG", "SGB 2", "AO", "VwVfG", "VwGO"}
TYPES = {"deadline", "obligation", "right", "procedure", "money", "penalty"}


def test_questions_are_complete_and_unique():
    assert len({q["id"] for q in QUESTIONS}) == len(QUESTIONS)
    for field in ("question_en", "question_de"):
        texts = [q[field].strip().lower() for q in QUESTIONS]
        assert all(texts) and len(set(texts)) == len(texts), field
    assert {q["law"] for q in QUESTIONS} <= LAWS
    assert {q["type"] for q in QUESTIONS} <= TYPES


def test_gold_ids_match_the_question_law():
    for q in QUESTIONS:
        assert q["gold"], q["id"]
        for gold in q["gold"]:
            assert re.fullmatch(rf"{re.escape(q['law'])} § \d+[a-z]?", gold), (q["id"], gold)


@pytest.mark.skipif(not (ROOT / "data/sections.jsonl").exists(), reason="run scripts/download_laws.py first")
def test_gold_ids_exist_in_the_corpus():
    lines = (ROOT / "data/sections.jsonl").read_text(encoding="utf-8").splitlines()
    corpus = {json.loads(line)["id"] for line in lines}
    missing = [(q["id"], g) for q in QUESTIONS for g in q["gold"] if g not in corpus]
    assert not missing
