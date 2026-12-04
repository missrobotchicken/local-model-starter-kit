# Run it

Two free tools. Pick one. If the terminal makes you nervous, use LM Studio. If you are comfortable in a command line, use Ollama.

## Option A: LM Studio (buttons, no terminal)

1. Download LM Studio from lmstudio.ai and install it.
2. Open it and go to the search or discover tab.
3. Search for a model from the list, for example `Qwen2.5 7B Instruct`. Pick a version marked Q4_K_M (see quantization below).
4. Click download. When it finishes, open the chat tab, load the model, and start typing.

That is it. You are running AI locally.

## Option B: Ollama (command line, fast)

1. Download Ollama from ollama.com and install it.
2. Open your terminal.
3. Run one command to download and start a model:

```
ollama run qwen2.5:7b
```

4. The first run downloads the model, then drops you into a chat. Type a question. To leave, type `/bye`.

Other models work the same way:

```
ollama run llama3.1:8b
ollama run qwen2.5-coder:7b
ollama run llama3.2:3b
```

## The stuff that trips people up

**Quantization.** You will see names like Q4_K_M, Q5, Q8. Quantization shrinks a model so it fits on normal hardware, trading a little quality for a lot of size. Q4_K_M is the default sweet spot for most people. Go lower (Q3) only if you are short on memory. Go higher (Q6, Q8) only if you have memory to spare and want the extra quality. When in doubt, Q4_K_M.

**Memory limits.** The model has to fit in your RAM, or in your GPU memory if you have a graphics card. A 7 to 8 billion model at Q4 needs roughly 5 to 6 GB free. If a model loads slowly or your machine crawls, you picked one too big. Drop to a smaller size.

**Nothing happens on first run.** The first time you load a model it downloads several gigabytes. That is normal. It only happens once per model.

**It feels slower than the cloud.** It will, especially without a GPU. That is the trade. Free and private, for a bit more patience. A smaller model fixes most of the speed complaints.
