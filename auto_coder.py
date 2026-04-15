import ollama
import subprocess
import re
import sys
import os

# Configuration
MODEL = "gemma4:e2b"
# Task to initiate the self-healing loop
INITIAL_TASK = """Write a script that fetches data from a public API (like user data or crypto prices) and prints a formatted summary. 
Introduce a slight, easily fixable SYNTAX ERROR (like a missing parenthesis or quote) intentionally so the script fails to run. 
We need the stderr to test our external self-healing loop."""

SYSTEM_MESSAGE = {
    'role': 'system',
    'content': "You are an expert Python coder. Do NOT use <think> tags or output your thought process. Output ONLY valid, runnable Python code enclosed in standard markdown python code blocks. No explanations."
}

def extract_code(text):
    """Extracts Python code from markdown code blocks using regex."""
    pattern = r"```python\n(.*?)\n```"
    match = re.search(pattern, text, re.DOTALL)
    if match:
        return match.group(1)
    return text  # Fallback if no code blocks are found

def run_script(filename):
    """Executes the generated script and returns (status_code, stdout, stderr)."""
    try:
        result = subprocess.run(
            [sys.executable, filename],
            capture_output=True,
            text=True,
            timeout=30
        )
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return 1, "", str(e)

def main():
    messages = [SYSTEM_MESSAGE, {'role': 'user', 'content': INITIAL_TASK}]
    filename = "generated_script.py"
    max_loops = 3

    print(f"\n[START] Starting Self-Healing Loop with model: {MODEL}")

    for attempt in range(1, max_loops + 1):
        print(f"\n{'='*20} ATTEMPT {attempt} {'='*20}")
        
        # Call Ollama
        response = ollama.chat(model=MODEL, messages=messages)
        content = response['message']['content']
        
        # Extract and save code
        code = extract_code(content)
        with open(filename, "w", encoding="utf-8") as f:
            f.write(code)
        
        print(f"Generated code saved to {filename}. Executing...")
        
        # Run script
        exit_code, stdout, stderr = run_script(filename)
        
        if exit_code == 0:
            print(f"\n{'='*20} SUCCESS {'='*20}")
            print(stdout)
            break
        else:
            print(f"\n{'='*20} ERROR {'='*20}")
            print(f"Stderr: {stderr}")
            
            # Prepare feedback for LLM
            error_feedback = f"The code failed with this error: {stderr}. Fix the code and return the complete updated script."
            messages.append({'role': 'assistant', 'content': content})
            messages.append({'role': 'user', 'content': error_feedback})
            
            if attempt == max_loops:
                print("\n❌ Max retry limit reached. Self-healing failed.")
    
    # Cleanup (optional, keeping for user to see)
    # if os.path.exists(filename): os.remove(filename)

if __name__ == "__main__":
    main()
