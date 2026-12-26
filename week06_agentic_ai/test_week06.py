import pytest

from aikit.testing import load
from week06_agentic_ai.tools import SENT_REMINDERS

work = load("week06_agentic_ai")


@pytest.fixture(autouse=True)
def nothing_sent():
    SENT_REMINDERS.clear()


def plan(*steps):
    """A pretend model that follows a fixed list of decisions."""
    remaining = list(steps)
    return lambda goal, trace: remaining.pop(0)


def use(tool, **arguments):
    return work.Decision(reason="test", action="use_tool", tool=tool, arguments=arguments)


FINISH = work.Decision(reason="test", action="finish", answer="Done.")
REMIND = use("send_fee_reminder", student_id=101, message="Please pay 10000.")
yes = lambda tool, arguments: True
no = lambda tool, arguments: False


def test_reads_then_finishes_without_asking_a_human():
    result = work.run("g", plan(use("get_fee_balance", student_id=101), FINISH), no)
    assert (result["status"], result["answer"]) == ("completed", "Done.")
    assert result["trace"][0]["result"] == {"pending": 10000}


def test_a_write_runs_only_after_approval():
    assert work.run("g", plan(REMIND, FINISH), yes)["status"] == "completed"
    assert len(SENT_REMINDERS) == 1


def test_a_refused_write_never_runs():
    result = work.run("g", plan(REMIND, FINISH), no)
    assert result["status"] == "rejected" and SENT_REMINDERS == []
    assert "error" in result["trace"][0]["result"]


@pytest.mark.parametrize("step", [
    use("get_student", student_id=999), use("get_student", wrong=1), use("drop_database")])
def test_stops_when_a_tool_fails(step):
    assert work.run("g", plan(step, FINISH), yes)["status"] == "failed"


def test_stops_on_an_unreadable_reply():
    def broken(goal, trace):
        raise ValueError("not JSON")
    assert work.run("g", broken, yes)["status"] == "failed"


def test_stops_at_the_step_limit():
    result = work.run("g", lambda goal, trace: use("get_student", student_id=101), yes, max_steps=3)
    assert result["status"] == "step_limit" and len(result["trace"]) == 3
