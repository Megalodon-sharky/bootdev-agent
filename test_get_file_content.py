from functions.get_file_content import get_file_content


def main():
    print("Test 1: lorem.txt (large file, should truncate)")
    result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")
    print()

    print("Test 2: calculator/main.py (smaller file)")
    result = get_file_content("calculator", "main.py")
    print(result)
    print()

    print("Test 3: calculator/pkg/calculator.py")
    result = get_file_content("calculator", "pkg/calculator.py")
    print(result)
    print()

    print("Test 4: /bin/cat (outside working directory - error)")
    result = get_file_content("calculator", "/bin/cat")
    print(result)
    print()

    print("Test 5: pkg/does_not_exist.py (file not found - error)")
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(result)


if __name__ == "__main__":
    main()
