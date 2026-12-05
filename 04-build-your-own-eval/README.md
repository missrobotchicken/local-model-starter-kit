# Build your own eval

The honest truth about local models: the public benchmarks do not tell you much. A model that tops a leaderboard can still be wrong for the one job you need it to do. The only score that matters is how well a model does *your* work, on *your* machine, on *your* data.

So stop guessing. Build a tiny eval of your own. It takes about thirty minutes and it is worth more than any chart online.

This folder gives you a script that does the heavy lifting.

## What is here

- `eval.py` - a small script. You give it your prompts and a list of models. It runs every prompt through every model using your local Ollama, then walks you through grading each answer pass or fail and prints a scorecard.
- `prompts.example.txt` - an example prompt file so you can see the format. Replace these with your own.

No extra installs. If you have Python 3 and Ollama, you have everything you need.

## How to use it

1. Install Ollama and pull the models you want to compare (see `../02-run-it.md`). For example:

   ```
   ollama pull qwen2.5:7b
   ollama pull llama3.1:8b
   ```

2. Make your own prompt file. Copy the example and replace the lines with ten to twenty real prompts from your actual work. Not clever test questions. The real stuff you do every day. Pull them from your last week of chats.

   ```
   cp prompts.example.txt prompts.txt
   ```

3. Run the eval:

   ```
   python eval.py --models qwen2.5:7b,llama3.1:8b
   ```

   It runs each prompt through each model and shows you the answers one at a time. For each answer you type `p` for pass or `f` for fail. Pass or fail keeps you honest, so no half points.

4. Read the scorecard at the end. The model that gets your work right most often wins, even if some leaderboard disagrees.

## The grading rule

Before you start, write one line for each prompt describing what a good answer looks like. Grade against that, not against your mood. A model passes only if the answer is one you would actually use without fixing it.

## Why this beats a leaderboard

A local model is useful not because it knows everything, but because it reasons well on your tasks and reaches the information it needs through your tools. That is exactly what this eval measures and what a benchmark cannot. Run it once and you will stop guessing which model to run. You will know.
