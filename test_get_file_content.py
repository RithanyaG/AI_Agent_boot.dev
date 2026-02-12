from functions.get_file_content import get_file_content

print("Test: Large file (should truncate)")
content = get_file_content("calculator", "lorem.txt")
print(f"Length: {len(content)}")
print(content)  # show last part to confirm truncation
print()

print("Test: calculator/main.py")
print(get_file_content("calculator", "main.py"))
print()

print("Test: pkg/calculator.py")
print(get_file_content("calculator", "pkg/calculator.py"))
print()

print("Test: /bin/cat (should error)")
print(get_file_content("calculator", "/bin/cat"))
print()

print("Test: missing file")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
