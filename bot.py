import re

REFUSAL = "I can't give investment advice, but I can explain our fees, hours, accounts and order types."
UNKNOWN = "I'm not sure about that. I can help with fees, hours, deposits, withdrawals and order types."

RULES = {
    "fee": "Each trade costs 0.5%, with a $2 minimum.",
    "hours": "Trading hours are Monday to Friday, 9:30 am to 4:00 pm Eastern Time.",
    "deposit": "The minimum deposit is $50 for a standard account.",
    "withdraw": "Withdrawals take 3 business days, starting the next business day.",
    "order": "A market order runs right away at the best available price. A limit order runs only at your price or better.",
}

ADVICE_PHRASES = ["investment advice", "should i buy", "which stock"]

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