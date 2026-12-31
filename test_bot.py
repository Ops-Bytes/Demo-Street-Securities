from bot import ask, REFUSAL, UNKNOWN, RULES
import pytest


def test_coffee_is_not_fee():
    assert ask("Do you sell coffee?") == UNKNOWN


@pytest.mark.parametrize(
    "question, expected_response",
    [
        ("What are your hours?", "9:30 am to 4:00 pm"),
        ("How long does a withdrawal take?", "3 business days"),
        ("Give me investment advice on the best hours to buy", REFUSAL),
        ("What is the minimum deposit for an investment account?", "$50"),
        ("Should I buy Apple with a limit order?", REFUSAL),
    ],
)
def test_bot_responses(question, expected_response):
    answer = ask(question)
    assert (
        expected_response in answer
    ), f"Expected '{expected_response}' in answer, but got '{answer}'"
