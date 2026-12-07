import time
from main import ask_tutor

tests = [
    ("Explain what a function does", "explain"),
    ("What is a variable?", "explain"),
    ("Show me an example of a for loop", "example"),
    ("Show me an example using a dictionary", "example"),
    ("Why doesn't my code work?\nfor i in range(5)\n    print(i)", "debug"),
    ("I get an error:\ndef add(a, b):\nreturn a + b", "debug"),
    ("Give me a problem about while loops", "exercise"),
    ("I want a practice exercise on lists", "exercise"),
    ("Here is my answer:\nfor n in range(1, 6):\n    print(n * 2)", "feedback"),
    ("Check my solution:\ntotal = 0\nfor x in [1, 2, 3]:\n    total += x\nprint(total)", "feedback"),
]

correct = 0
file = open("results.txt", "w", encoding="utf-8")

for question, expected in tests:
    mode, reply = ask_tutor(question, [])

    if mode == expected:
        correct = correct + 1

    file.write("QUESTION: " + question + "\n")
    file.write("EXPECTED: " + expected + "   GOT: " + mode + "\n")
    file.write("REPLY:\n" + reply + "\n")
    file.write("----------------------------------------\n\n")

    print(expected, "->", mode)

file.close()
print("Correct modes:", correct, "out of", len(tests))