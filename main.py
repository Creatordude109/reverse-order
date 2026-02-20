
print("Enter a word (or 'exit' to quit):")
while True:
    try:
        s = input().strip()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye.")
        break

    if s.lower() == "exit":
        print("Goodbye.")
        break

    i = len(s) - 1
    rev = ""
    while i >= 0:
        rev += s[i]
        i -= 1

    print(rev)
