from logic_utils import (
    check_guess,
    get_range_for_difficulty,
    parse_guess,
    update_score,
)

def test_winning_guess():
    # If the secret is 50 and guess is 50, it should be a win
    outcome, message = check_guess(50, 50)
    assert outcome == "Win"
    assert message == "🎉 Correct!"

def test_guess_too_high():
    # If secret is 50 and guess is 60, hint should be "Too High"
    outcome, message = check_guess(60, 50)
    assert outcome == "Too High"
    assert message == "📈 Go LOWER!"

def test_guess_too_low():
    # If secret is 50 and guess is 40, hint should be "Too Low"
    outcome, message = check_guess(40, 50)
    assert outcome == "Too Low"
    assert message == "📉 Go HIGHER!"

def test_too_high_and_too_low_apply_same_penalty():
    assert update_score(20, "Too High", 2) == 15
    assert update_score(20, "Too Low", 2) == 15

def test_win_score_decreases_by_attempt_and_has_minimum():
    assert update_score(5, "Win", 1) == 95
    assert update_score(5, "Win", 10) == 15
    assert update_score(5, "Win", 11) == 15

def test_get_range_for_difficulty():
    assert get_range_for_difficulty("Easy") == (1, 20)
    assert get_range_for_difficulty("Normal") == (1, 100)
    assert get_range_for_difficulty("Hard") == (1, 50)
    assert get_range_for_difficulty("Unknown") == (1, 100)

def test_parse_guess():
    assert parse_guess("42") == (True, 42, None)
    assert parse_guess("42.9") == (True, 42, None)
    assert parse_guess("") == (False, None, "Enter a guess.")
    assert parse_guess("oops") == (False, None, "That is not a number.")
