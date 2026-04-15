# Local Self-Healing Code Execution Loop

A minimal MVP demonstrating how a local LLM (via Ollama) can self-correct code based on execution feedback. The system generates code, attempts to run it, captures errors, and provides those errors back to the LLM for correction.

## Tech Stack
- **Language:** Python 3.10+
- **LLM Runner:** Ollama
- **Model:** `gemma4:e2b` (Optimized Gemma Variant)

## Setup Steps
1. Install [Ollama](https://ollama.com/).
2. Pull the model: `ollama pull gemma4:e2b`.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Run Steps
Execute the main script:
```bash
python auto_coder.py
```

## Test Steps
1. The script will automatically prompt the LLM to write a script with an intentional error.
2. Observe the first attempt failing with an error separator.
3. Observe the second attempt (or third) resolving the error and printing the "SUCCESS" summary.

## Explanation of Each Code File/Module
- `auto_coder.py`: The main loop logic. Manages chat history, regex extraction, and subprocess execution.
- `requirements.txt`: Project dependencies (only `ollama`).
- `generated_script.py`: A temporary file created during execution to hold the LLM-generated code.

## Use Cases
- **Automated Debugging:** Speeding up the development cycle by letting the AI fix syntax and logic errors.
- **Agentic Workflows:** Powering AI agents that need to execute code to solve complex tasks.
- **Robust Code Generation:** Ensuring generated code is actually runnable before presenting it to the user.

## Future Feature Ideas
- **External Dependency Management:** Automatically install missing libraries via `pip`.
- **Advanced AST Analysis:** Using Python's `ast` module to validate code structure before execution.
- **Unit Test Integration:** Having the LLM write and run unit tests for the generated code.
