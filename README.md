# Ai-Agent-Cli-Tool

A toy version of Claude Code, built to learn how coding agents work. You give it a task in the terminal, and a language model works on it by calling a small set of tools until it has an answer.

It works on the sample project in `calculator/`.

## How it works

1. `main.py` sends your prompt, the system prompt and the tool schemas to a model through OpenRouter.
2. If the model asks for tools, `call_function.py` runs them and adds the results to the conversation.
3. This repeats until the model replies without asking for a tool, for up to 20 rounds. If it is still asking for tools after that, the program exits with code 1.

The loop is written by hand on top of the `openai` SDK, with no agent framework.

| Tool | What it does | Limit |
|---|---|---|
| `get_files_info` | Lists a directory with file sizes | |
| `get_file_content` | Reads a file | First 10,000 characters |
| `write_file` | Creates or overwrites a file | |
| `run_python_file` | Runs a `.py` file with optional arguments | 30 seconds |

## Setup

You need Python 3.12+, [uv](https://docs.astral.sh/uv/) and an [OpenRouter](https://openrouter.ai/) API key.

```bash
git clone https://github.com/elatedblade/Ai-Agent-Cli-Tool.git
cd Ai-Agent-Cli-Tool
uv sync
echo 'OPENROUTER_API_KEY=your-key' > .env
```

## Usage

Run it from the root of the repo:

```bash
uv run main.py "how does the calculator evaluate an expression?"
uv run main.py "run the calculator's tests" --verbose
```

`--verbose` also prints token counts, tool arguments and tool results.

The model is set to `openrouter/free` in `main.py`, so results can vary between runs. To work on another folder, change `working_directory` in `call_function.py`.

## Safety

The working directory is set in code rather than by the model, and every tool refuses paths outside it. **This is a guardrail, not a sandbox.** The agent can write a Python file and then run it, and that script has the same access to your machine as you do. It also overwrites files without asking, so commit your work first.

## Checking the tools

The `test_*.py` files in the root are scripts that call each tool and print the result, including paths that should be refused:

```bash
uv run test_run_python_file.py
```

`test_write_file.py` overwrites two sample text files in `calculator/`.

## License

See [LICENSE](LICENSE).
