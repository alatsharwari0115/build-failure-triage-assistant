
import pytest
from runbooks import best_runbook, load_runbooks

runbook_count = 6

def test_runbook_loader_count_matches_with_actual_runbook_count():
    assert len(load_runbooks()) == runbook_count

def test_runbook_loader_steps_for_out_of_disk_matches_with_actual_runbook():
    loaded = load_runbooks()
    assert len(loaded["out_of_disk"]["steps"]) == 3

@pytest.mark.parametrize(
    ("log_text", "expected_name"),
    [
        ("Error: No space left on device", "out_of_disk"),
        ("nonsense gibberish xyz123", None),
    ],
)
def test_best_runbook(log_text, expected_name):
    runbooks = load_runbooks()
    name, score = best_runbook(log_text, runbooks)

    assert name == expected_name
    if expected_name is None:
        assert score == 0
    else:
        assert score > 0

       
