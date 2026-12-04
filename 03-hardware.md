# Hardware

You need less than you think. Here is the quick version.

## The one rule

A model has to fit in memory to run well. That means your RAM, or your GPU memory if you have a dedicated graphics card. The model file size plus about 2 GB of overhead has to fit.

A 7 to 8 billion model at Q4 is roughly 5 GB. So 16 GB of RAM runs it comfortably, and an 8 GB GPU runs it fast.

## Rough tiers

| What you have | What runs well |
| --- | --- |
| 8 GB RAM, no GPU | 3B models, slowly. Doable for simple tasks. |
| 16 GB RAM, no GPU | 7 to 8B models. The sweet spot for most people. |
| 16 GB+ RAM with an 8 GB+ GPU | 7 to 14B models, fast. |
| 32 GB+ RAM or a 24 GB GPU | 32B models, and 70B if you are patient. |
| Apple Silicon Mac | Unified memory does the work. 16 GB handles 8B, 32 GB+ handles the bigger ones. |

## Want the exact numbers for your machine

Last week we built a calculator that tells you what your specific machine can run, and whether local or cloud is cheaper for you.

Use it here: https://calc.kineticseas.com

This kit tells you what to run. That calculator tells you what your machine can handle. Use them together.
