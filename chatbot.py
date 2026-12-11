import json
import re

EXIT_WORDS = {"bye", "exit", "quit"}
YES_WORDS = {"yes", "yeah", "yep", "sure"}
NO_WORDS = {"no", "nope", "nah", "thanks", "thank"}
FOLLOW_UP = re.compile(r"\b(more|details|detail|explain|elaborate|that|it)\b")


def load_data(filename="faqs.json"):
    try:
        with open(filename, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Error: faqs.json not found. Keep it in the same folder as chatbot.py.")
    except json.JSONDecodeError:
        print("Error: faqs.json has a formatting mistake (check your commas).")
    return None
def normalize(text):
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s']", " ", text)
    return re.sub(r"\s+", " ", text).strip()
def find_intents(text, intents):
    matched = []
    for name, data in intents.items():
        for keyword in data["keywords"]:
            if re.search(rf"\b{re.escape(keyword)}\b", text):
                matched.append(name)
                break
    return matched
def extract_name(text, matched):
    m = re.search(r"(?:my name is|name is|call me)\s+([a-z]+)", text)
    if m:
        return m.group(1).capitalize()
    if len(text.split()) == 1 and text.isalpha() and not matched:
        return text.capitalize()
    return None


def find_order_number(text):
    m = re.search(r"\border(?:\s+(?:no|number|id))?\s+(\d{4,})", text)
    return m.group(1) if m else None


def goodbye(name):
    who = f", {name}" if name else ""
    print(f"Bot: Thanks for chatting{who}! Have a great day. Goodbye!")
def main():
    data = load_data()
    if data is None:
        return

    intents = data["intents"]
    name = None
    last_topic = None
    fails = 0
    state = "ask_name"

    print(f"=== {data['business_name']} Support Assistant ===")
    print("(Type 'bye', 'exit' or 'quit' anytime to leave.)")
    print("Bot: Hi! I'm your virtual assistant. What's your name?")

    while True:
        raw = input("You: ")
        text = normalize(raw)

        if not text:
            print("Bot: I didn't catch that. Please type your question.")
            continue

        words = set(text.split())
        if words & EXIT_WORDS:
            goodbye(name)
            break

        matched = find_intents(text, intents)

        # Stage 1: get the user's name
        if state == "ask_name":
            state = "help"
            name = extract_name(text, matched)
            if name:
                print(f"Bot: Nice to meet you, {name}! Ask me about hours, "
                      "shipping, returns, payments or warranty.")
                continue

        # Stage 3: after an answer, we asked "anything else?"
        if state == "resolved" and not matched:
            if words & NO_WORDS:
                goodbye(name)
                break
            if words & YES_WORDS:
                state = "help"
                print("Bot: Sure, what else would you like to know?")
                continue

        # Order number lookup (regex)
        order_id = find_order_number(text)
        if order_id:
            print(f"Bot: Order {order_id} is confirmed and will be shipped "
                  "within 2 business days.")
            state = "resolved"
            print("Bot: Is there anything else I can help you with?")
            continue

        # Stage 2: answer the question(s)
        if matched:
            fails = 0
            for intent in matched:
                print("Bot:", intents[intent]["response"])
            topics = [m for m in matched if m != "greeting"]
            if topics:
                last_topic = topics[-1]
                state = "resolved"
                print("Bot: Is there anything else I can help you with?")
            else:
                state = "help"
        elif last_topic and FOLLOW_UP.search(text):
            info = intents[last_topic]
            print("Bot:", info.get("details", info["response"]))
        else:
            fails += 1
            if fails >= 2:
                print("Bot: I'm still not sure I understand. Please contact our "
                      "team at support@technest.example or call 1800-123-456.")
            else:
                print("Bot: Sorry, I didn't understand that. I can help with "
                      "hours, shipping, returns, payments, warranty and contact details.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nBot: Chat ended. Goodbye!")
