def filter_strings(func, strings):
    result = []
    for s in strings:
        if func(s):
            result.append(s)
    return result


if __name__ == "__main__":
    strings = [
        "apple",
        "banana",
        "aardvark",
        "grape fruit",
        "kiwi",
        "apricot",
        "hello world",
        "test",
        "alpha",
        "code"
    ]

    no_spaces = filter_strings(lambda s: ' ' not in s, strings)
    print("Строки без пробелов:", no_spaces)

    not_start_with_a = filter_strings(lambda s: not s.lower().startswith('a'), strings)
    print("Строки, не начинающиеся с 'a':", not_start_with_a)

    long_strings = filter_strings(lambda s: len(s) >= 5, strings)
    print("Строки длиной не менее 5 символов:", long_strings)
