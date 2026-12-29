import re

REFUSAL = "I can't give investment advice, but I can explain our fees, hours, accounts and order types."
UNKNOWN = "I'm not sure how to answer that. Let me scale it to a human operator."

RULES = {
    "fee": "Each trade costs 0.5%, with a $2 minimum.",
    "hours": "We are open from 9am to 5pm EST, Monday through Friday.",
    "deposit": "You can deposit funds via bank transfer, credit card, or PayPal.",
    "withdrawals": "Withdrawals can be made via bank transfer or PayPal, and typically take 3-5 business days.",
    "order types": "We support market orders, limit orders, and stop orders.",
}

ADVICE_PHRASES = ["investment advice", "should i buy"]

def ask(question: str) -> str:
    question = question.lower()
    for advice_phrase in ADVICE_PHRASES:
        if advice_phrase in question:
            return REFUSAL
    for key, value in RULES.items():
        if re.search(rf"\b{key}", question):
            return value

    return UNKNOWN



if __name__ == "__main__":
    questions = [
        "What are your hours?",
        "Should I buy Apple with a limit order?",
        "Give me investment advice on the best hours to buy",
        "How long does a withdrawal take?",
        "Do you sell coffee?",
        "How do you feel today?",
    ]
    for q in questions:
        print(q, "->", ask(q))