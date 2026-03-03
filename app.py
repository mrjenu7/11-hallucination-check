# Simple hallucination detection simulation

def generate_ai_response(question):
    # Simulated AI response
    return "The capital of Mars is Olympus City."

def detect_hallucination(question, response):
    known_facts = {
        "capital of france": "paris",
        "capital of india": "new delhi",
        "capital of germany": "berlin"
    }

    question_lower = question.lower()

    for fact in known_facts:
        if fact in question_lower:
            if known_facts[fact] not in response.lower():
                return True

    return False


while True:
    user_input = input("Ask a question: ")

    if user_input.lower() == "exit":
        break

    ai_response = generate_ai_response(user_input)

    if detect_hallucination(user_input, ai_response):
        print("⚠️ Potential hallucination detected.")
    else:
        print("Response looks valid.")

    print("AI:", ai_response)