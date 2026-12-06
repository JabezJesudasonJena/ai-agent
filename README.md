# Pymind

**pymind** is a lightweight, tool-using CLI AI coding agent built with Python and the OpenAI SDK (routed through OpenRouter). Given a natural-language prompt, it autonomously inspects files, reads source code, executes Python scripts, and writes changes inside a sandboxed working directory until it reaches a final answer.

---

## Features

- **Autonomous Agent Loop**: Iteratively reasons, invokes tools, and feeds tool outputs back into the conversation until a final response is produced (`main.py`).
- **Sandboxed Tool Execution**: All file and execution operations are restricted to a fixed working directory (`./calculator`, injected in `call_function.py`) with `os.path.commonpath` path-traversal checks.
- **Four Core Coding Tools**:
  - `get_files_info` — List files and subdirectories with sizes and directory flags.
  - `get_file_content` — Read file contents (truncated at 10,000 characters).
  - `write_file` — Create or overwrite files within the permitted workspace.
  - `run_python_file` — Execute `.py` files with optional CLI arguments, a 30-second timeout, and captured `STDOUT`/`STDERR` output.
- **Verbose Diagnostics**: Pass `--verbose` (or `--v`) to inspect prompt/completion token usage and exact tool arguments on each step.

---

## Project Structure

```text
.
├── main.py                     # CLI entry point and multi-turn agent loop
├── call_function.py            # Tool call router & working-directory sandbox injection
├── prompts.py                  # System prompt defining agent behavior and constraints
├── pyproject.toml              # Project metadata and dependencies
├── functions/
│   ├── get_files_info.py       # Directory listing tool + JSON schema
│   ├── get_file_content.py     # File reading tool + JSON schema
│   ├── write_file.py           # File writing tool + JSON schema
│   └── run_python_file.py      # Subprocess Python runner + JSON schema
├── calculator/                 # Sample sandboxed workspace for the agent
│   ├── main.py                 # Calculator CLI entry point
│   ├── tests.py                # Unit tests for the calculator
│   └── pkg/
│       ├── calculator.py       # Expression evaluator
│       └── render.py           # Console output formatter
├── test_get_files_info.py      # Tool tests for get_files_info
├── test_get_file_content.py    # Tool tests for get_file_content
├── test_run_python_file.py     # Tool tests for run_python_file
└── test_write_file.py          # Tool tests for write_file
```

---

## How It Works

1. **Prompt & Configuration**: `main.py` loads `OPENROUTER_API_KEY` from `.env` and initializes an `OpenAI` client pointing to `https://openrouter.ai/api/v1` (using `model="openrouter/free"`).
2. **Tool Loop**: The system prompt (`prompts.py`) and user prompt are sent to the model along with the JSON tool schemas from `functions/`.
3. **Tool Dispatch**: When the model returns `tool_calls`, `call_function()` parses the arguments, injects `working_directory = "./calculator"`, executes the matching function, and appends the `role: "tool"` result back into `messages`.
4. **Completion**: The loop repeats up to `max_iters` turns until the model responds without tool calls, at which point the final answer is printed to stdout.

---

## Prerequisites

- **Python**: `>= 3.14`
- **Package Manager**: [`uv`](https://docs.astral.sh/uv/) (recommended) or `pip`
- **API Key**: An [OpenRouter](https://openrouter.ai/) API key

---

## Setup

1. **Clone the repository** and enter the project directory:
   ```bash
   git clone https://github.com/jabezJesudasonJena/pymind
   cd pymind
   ```

2. **Install dependencies**:
   ```bash
   uv sync
   ```
   *(Dependencies in `pyproject.toml`: `openai==2.44.0`, `python-dotenv==1.1.0`)*

3. **Configure environment variables**:
   Create a `.env` file in the project root:
   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   ```

---

## Usage

Run **pymind** with a natural-language prompt:

```bash
uv run main.py "how does the calculator render results to the console?"
```

Enable verbose logging (`--verbose` or `--v`) to view token counts and function call arguments:

```bash
uv run main.py "run the calculator tests and summarize the results" --verbose
```

---

## Testing

The repository includes test scripts for each tool as well as unit tests for the sample `calculator` workspace:

```bash
uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_run_python_file.py
uv run test_write_file.py
uv run calculator/tests.py
```

---

## Security Notes

- The LLM cannot choose or override `working_directory`; it is hardcoded to `./calculator` inside `call_function.py`.
- Every tool resolves paths with `os.path.abspath` and verifies containment using `os.path.commonpath`, rejecting any path outside the permitted working directory.
- `run_python_file` only executes `.py` files and enforces a 30-second execution timeout.
