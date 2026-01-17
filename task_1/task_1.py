def is_palindrome(s):
    s_clean = []
    for char in s:
        if char.isalpha() or char.isdigit():
            s_clean.append(char.lower())
    return s_clean == s_clean[::-1]