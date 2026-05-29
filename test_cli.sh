#!/bin/bash

echo "=== Test 1: get_files_info with root directory ==="
uv run main.py "what files are in the root?"
echo ""

echo "=== Test 2: get_files_info with pkg directory ==="
uv run main.py "list the contents of the pkg directory"
echo ""

echo "=== Test 3: get_file_content ==="
uv run main.py "read the contents of main.py"
echo ""

echo "=== Test 4: write_file ==="
uv run main.py "write 'hello' to main.txt"
echo ""

echo "=== Test 5: run_python_file ==="
uv run main.py "run main.py"
echo ""
