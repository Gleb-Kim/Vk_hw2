from collections import deque

def is_palindrome_ver_pointer(s: str) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

def is_palindrome_ver_deque(s: str) -> bool:
    dq = deque(s)
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True


s1, s2 = "12345", "abcba"
print("s1 is palindrome:", is_palindrome_ver_deque(s1), is_palindrome_ver_pointer(s1))
print("s2 is palindrome:", is_palindrome_ver_deque(s2), is_palindrome_ver_pointer(s2))
