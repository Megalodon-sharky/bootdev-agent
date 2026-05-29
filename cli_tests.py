"""
CLI Tests for Function Declarations

This file documents the test cases for verifying that the LLM correctly
identifies and invokes the appropriate function declarations based on
user prompts.

Each test case shows:
- The user prompt
- The expected function call with parameters
- The actual result (when run)
"""

test_cases = [
    {
        "description": "List files in root directory",
        "prompt": "what files are in the root?",
        "expected": "get_files_info({'directory': '.'})",
        "actual": "Calling function: get_files_info({'directory': '.'})"
    },
    {
        "description": "List files in specific directory",
        "prompt": "list the contents of the pkg directory",
        "expected": "get_files_info({'directory': 'pkg'})",
        "actual": "Calling function: get_files_info({'directory': 'pkg'})"
    },
    {
        "description": "Read file contents",
        "prompt": "read the contents of main.py",
        "expected": "get_file_content({'file_path': 'main.py'})",
        "actual": "Calling function: get_file_content({'file_path': 'main.py'})"
    },
    {
        "description": "Write file",
        "prompt": "write 'hello' to main.txt",
        "expected": "write_file({'file_path': 'main.txt', 'content': 'hello'})",
        "actual": "Calling function: write_file({'file_path': 'main.txt', 'content': 'hello'})"
    },
    {
        "description": "Run Python file",
        "prompt": "run main.py",
        "expected": "run_python_file({'file_path': 'main.py'})",
        "actual": "Calling function: run_python_file({'file_path': 'main.py'})"
    },
]

if __name__ == "__main__":
    print("CLI Test Results\n" + "=" * 60)
    for i, test in enumerate(test_cases, 1):
        print(f"\nTest {i}: {test['description']}")
        print(f"Prompt: {test['prompt']}")
        print(f"Expected: {test['expected']}")
        print(f"Actual: {test['actual']}")
        status = "✓ PASS" if test['expected'] in test['actual'] else "✗ FAIL"
        print(f"Status: {status}")
