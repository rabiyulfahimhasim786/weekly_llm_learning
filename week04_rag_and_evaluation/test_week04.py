from aikit.testing import FakeClient, load

work = load("week04_rag_and_evaluation")
HITS = [{"source": "fees.md", "text": "The fine is capped at 3,000 rupees.", "score": 0.9},
        {"source": "library.md", "text": "Books are lent for 14 days.", "score": 0.4}]


def search(question, k=4):
    return HITS[:k]


def test_1_messages_hold_the_sources_and_the_question():
    system, user = work.build_messages("What is the cap?", HITS)
    assert system["role"] == "system" and user["role"] == "user"
    for part in ("fees.md", "3,000", "library.md", "What is the cap?"):
        assert part in user["content"]


def test_2_only_real_citations_count():
    client = FakeClient("3,000 rupees [fees.md] [made_up.md]")
    assert work.answer(client, "m", "Cap?", search)["sources"] == ["fees.md"]


def test_3_hit_rate_skips_unanswerable_questions():
    questions = [{"question": "a", "source": "fees.md", "must_mention": "Capped"},
                 {"question": "b", "source": "library.md", "must_mention": "14 days"},
                 {"question": "c", "source": None, "must_mention": None}]
    assert work.hit_rate(questions, search, k=1) == 0.5
    assert work.hit_rate(questions, search, k=2) == 1.0


def test_3_the_right_file_with_the_wrong_text_is_a_miss():
    questions = [{"question": "a", "source": "library.md", "must_mention": "Sunday"},
                 {"question": "b", "source": "library.md", "must_mention": "3,000"}]
    assert work.hit_rate(questions, search, k=2) == 0.0


def test_4_grading():
    fees = {"source": "fees.md", "must_mention": "Rupees"}
    nothing = {"source": None, "must_mention": None}
    assert work.grade(fees, {"answer": "3,000 rupees [fees.md]", "sources": ["fees.md"]})
    assert not work.grade(fees, {"answer": "3,000 rupees", "sources": []})
    assert work.grade(nothing, {"answer": "NOT_FOUND", "sources": []})
    assert not work.grade(nothing, {"answer": "Behind the gym.", "sources": []})
