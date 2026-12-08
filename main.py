import os
import sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import BASE_PROMPT, MODE_PROMPTS
import tiktoken

load_dotenv()

if os.getenv('GROQ_API_KEY') == '' or os.getenv('GROQ_API_KEY') is None:
    sys.exit('ERROR: \n\nEnter your API Key into the .env variable.')

MODEL = 'openai/gpt-oss-120b'

encoder = tiktoken.get_encoding("o200k_base")

client = OpenAI(
    api_key=os.getenv('GROQ_API_KEY'),
    base_url='https://api.groq.com/openai/v1'
)


def looks_like_code(text):
    return "\n" in text or "print(" in text or "):" in text


def detect_mode(text):
    t = text.lower()
    if any(w in t for w in ["my answer", "my solution", "check my", "is this right"]):
        return "feedback"
    if any(w in t for w in ["exercise", "practice", "problem", "challenge", "quiz"]):
        return "exercise"
    if any(w in t for w in ["example", "show me", "demonstrate"]):
        return "example"
    if any(w in t for w in ["error", "bug", "doesn't work", "not working", "fix", "wrong"]) or looks_like_code(text):
        return "debug"
    return "explain"


usage_log = []


def ask_tutor(user_text, history):
    mode = detect_mode(user_text)
    messages = [{"role": "system", "content": BASE_PROMPT + " " + MODE_PROMPTS[mode]}
                ] + history[-6:] + [{"role": "user", "content": user_text}]
    try:
        response = client.chat.completions.create(
            model=MODEL, messages=messages)
    except Exception as e:
        return mode, "Sorry, something went wrong: " + str(e)
    reply = response.choices[0].message.content or "(No response, try to rephrase.)"
    history.extend([{"role": "user", "content": user_text},
                   {"role": "assistant", "content": reply}])
    usage_log.append({"input_tokens": response.usage.prompt_tokens,
                     "output_tokens": response.usage.completion_tokens})
    return mode, reply


def show_tokens(text):
    ids = encoder.encode(text)
    pieces = [encoder.decode([id]) for id in ids]
    print(f"{len(ids)} tokens")
    print("Token IDs:", ids)
    print("Pieces:   ", pieces)


def cost_report():
    price_in = 0.33
    price_out = 0.71

    total_in = 0
    total_out = 0

    for u in usage_log:
        total_in = total_in + u["input_tokens"]
        total_out = total_out + u["output_tokens"]

    cost = (total_in * price_in + total_out * price_out) / 1000000

    print("Questions asked:", len(usage_log))
    print("Tokens sent:", total_in)
    print("Tokens received:", total_out)
    print("Cost: $", round(cost, 6))


def read_user_input():
    text = input("\nYou: ")
    if text != "/code":
        return text

    print("Paste your code. Type END when done.")
    code = ""
    while True:
        line = input()
        if line == "END":
            break
        code = code + line + "\n"

    question = input("Your question: ")
    return question + "\n" + code


def main():
    history = []
    print("Python Tutor is ready! Type 'quit' to exit.")
    while True:
        text = read_user_input()
        if text.lower() in ("quit", "exit"):
            cost_report()
            break
        if text.startswith('/tokens '):
            show_tokens(text[len("/tokens "):])
            continue
        if text == '/cost':
            cost_report()
            continue
        mode, reply = ask_tutor(text, history)
        print(f"\n[Mode: {mode}]\n{reply}")


if __name__ == "__main__":
    main()
