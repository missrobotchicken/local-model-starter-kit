#!/usr/bin/env python3
"""
Build your own local-model eval.

Runs every prompt in a prompt file through every model you name, using your
local Ollama, then walks you through grading each answer pass or fail and
prints a scorecard.

Requires Python 3 and a running Ollama (https://ollama.com). No other installs.

Examples:
    python eval.py --models qwen2.5:7b,llama3.1:8b
    python eval.py --models qwen2.5:7b,llama3.1:8b --prompts prompts.txt
    python eval.py --models qwen2.5:7b --auto        # skip grading, just print answers
"""

import argparse
import json
import sys
import urllib.error
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/generate"


def load_prompts(path):
    """Read a prompt file. One prompt per line. Blank lines and # comments are ignored."""
    prompts = []
    try:
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line and not line.startswith("#"):
                    prompts.append(line)
    except FileNotFoundError:
        sys.exit(f"Prompt file not found: {path}\nMake one with: cp prompts.example.txt prompts.txt")
    if not prompts:
        sys.exit(f"No prompts found in {path}. Add some real prompts, one per line.")
    return prompts


def ask(model, prompt):
    """Send one prompt to one model through Ollama and return the answer text."""
    payload = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8")
    req = urllib.request.Request(OLLAMA_URL, data=payload, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("response", "").strip()
    except urllib.error.URLError as err:
        return f"[ERROR talking to Ollama: {err}. Is Ollama running? Is the model pulled?]"


def grade(answer):
    """Ask the user to grade one answer. Returns True for pass, False for fail."""
    while True:
        choice = input("Grade this answer (p = pass, f = fail, s = skip): ").strip().lower()
        if choice in ("p", "pass"):
            return True
        if choice in ("f", "fail"):
            return False
        if choice in ("s", "skip"):
            return None
        print("Type p, f, or s.")


def main():
    parser = argparse.ArgumentParser(description="Run your own local-model eval.")
    parser.add_argument("--models", required=True,
                        help="Comma-separated model names, e.g. qwen2.5:7b,llama3.1:8b")
    parser.add_argument("--prompts", default="prompts.txt",
                        help="Path to your prompt file (default: prompts.txt)")
    parser.add_argument("--auto", action="store_true",
                        help="Just print answers without grading")
    args = parser.parse_args()

    models = [m.strip() for m in args.models.split(",") if m.strip()]
    prompts = load_prompts(args.prompts)

    # scores[model] = [passes, fails]
    scores = {m: [0, 0] for m in models}

    print(f"\nRunning {len(prompts)} prompts through {len(models)} models.\n")

    for i, prompt in enumerate(prompts, 1):
        print("=" * 70)
        print(f"PROMPT {i} of {len(prompts)}:\n{prompt}\n")
        for model in models:
            print("-" * 70)
            print(f"MODEL: {model}\n")
            answer = ask(model, prompt)
            print(answer + "\n")
            if not args.auto:
                result = grade(answer)
                if result is True:
                    scores[model][0] += 1
                elif result is False:
                    scores[model][1] += 1
                print()

    if args.auto:
        print("\nDone. You ran with --auto, so nothing was graded.")
        return

    print("\n" + "=" * 70)
    print("SCORECARD")
    print("=" * 70)
    ranked = sorted(models, key=lambda m: scores[m][0], reverse=True)
    for model in ranked:
        passes, fails = scores[model]
        total = passes + fails
        pct = (100 * passes / total) if total else 0
        print(f"{model:<24} {passes} pass / {fails} fail   ({pct:.0f}%)")
    print()
    winner = ranked[0]
    print(f"On your work, {winner} got the most right. Run that one. "
          f"Ignore the leaderboards.")


if __name__ == "__main__":
    main()
