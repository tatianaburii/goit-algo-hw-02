def check_brackets(text: str) -> bool:
    pairs = {')': '(', ']': '[', '}': '{'}
    opening = set(pairs.values())
    stack = []

    for ch in text:
        if ch in opening:
            stack.append(ch)

        elif ch in pairs:
            if not stack:
                return True

            expected_open = pairs[ch]
            if stack[-1] != expected_open:
                return False

            stack.pop()

    return not stack


examples = [
    "( ){[ 1 ]( 1 + 3 )( ){ }}",
    "( 23 ( 2 - 3);",
    "( 11 }:"
]

for s in examples:
    print(f"{s}: {check_brackets(s)}")

if __name__ == "__main__":
    user_input = input("Input a string to check brackets: ")
    result = check_brackets(user_input)
    print(result)
