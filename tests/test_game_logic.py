from logic_utils import check_guess, update_score

def test_winning_guess():
    # If the secret is 50 and guess is 50, it should be a win
    result = check_guess(50, 50)
    assert result == "Win"

def test_guess_too_high():
    # If secret is 50 and guess is 60, hint should be "Too High"
    result = check_guess(60, 50)
    assert result == "Too High"

def test_guess_too_low():
    # If secret is 50 and guess is 40, hint should be "Too Low"
    result = check_guess(40, 50)
    assert result == "Too Low"

def test_too_high_and_too_low_apply_same_penalty():
    assert update_score(20, "Too High", 2) == 15
    assert update_score(20, "Too Low", 2) == 15

def test_win_score_decreases_by_attempt_and_has_minimum():
    assert update_score(5, "Win", 1) == 95
    assert update_score(5, "Win", 10) == 15
    assert update_score(5, "Win", 11) == 15
