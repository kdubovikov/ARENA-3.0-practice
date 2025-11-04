def max_substring_len(s: str) -> int:
    if len(s) < 2:
        return len(s)

    start = 0
    end = 1
    last_seen = {s[start]: start}
    max_len = 1

    while end < len(s):
        if s[end] not in last_seen or last_seen[s[end]] < start:
            max_len = max(max_len, end - start + 1)
            last_seen[s[end]] = end
            end += 1
        else:
            start = end + 1
            end = max(start + 1, end)

    return max_len


print(max_substring_len("abcabcbb"))
