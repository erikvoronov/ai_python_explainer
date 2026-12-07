# AI Python Tutor

A simple terminal tutor for beginner Python learners, using Groq's free API (gpt-oss-120b).

It can explain concepts, show examples, debug code, give exercises, and give feedback on your answers. It picks the mode based on what you type.

## Setup

1. `py -m pip install -r requirements.txt`
2. Get a free key at console.groq.com
3. Make a `.env` file with `GROQ_API_KEY=key`

## Run

`py main.py`

Commands:
- `/code` - paste code (type END when done)
- `/tokens <text>` - show tokens
- `/cost` - show token usage and cost
- `quit` - exit

## Evaluation

`py evaluation.py` runs 10 test questions and saves the replies to `results.txt`. It got the right mode 10/10 times.
