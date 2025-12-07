from collections import deque


def is_palindrome(string: str) -> bool:
    cleaned_str = "".join(ch.lower() for ch in string if ch.isalnum())
    my_deque = deque()
    for char in cleaned_str:
        my_deque.append(char)

    while len(my_deque) > 1:
        if my_deque.popleft() != my_deque.pop():
            return False
    return True

if __name__ == "__main__":
    test_strings = ["racecar", "hello", "A man a plan a canal Panama", "No 'x' in Nixon", "121"]
    for s in test_strings:
        result = is_palindrome(s)
        print(f'"{s}" is a palindrome: {result}')

