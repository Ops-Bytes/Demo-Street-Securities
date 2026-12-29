from bot import ask, REFUSAL, UNKNOWN, RULES

def test_coffee_is_not_fee():
    assert ask("Do you sell coffee?") == UNKNOWN