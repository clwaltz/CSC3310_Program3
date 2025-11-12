def MS_backtracking(a, b, i = 0, j = 0, cur = ""):
    if i == len(a) or j == len(b):
        return cur
    best = cur
    if a[i] == b[j]:
        best = max(best, MS_backtracking(a, b, i + 1, j + 1, cur + a[i]), key=len)
    best = max(best, MS_backtracking(a, b, i + 1, j, ""), key=len)
    best = max(best, MS_backtracking(a, b, i, j + 1, ""), key=len)
    return best


if __name__ == "__main__":
    a = "orangeapple"
    b = "orapple"
    print(MS_backtracking(a, b))


# Pseudocode for true backtracking
"""
FUNCTION MS_backtracking(a, b, i = 0, j = 0, cur = ""):
    IF i >= length(a) OR j >= length(b):
        RETURN cur
    best = cur
    IF a[i] == b[j]:
        best = MAX(best, MS_backtracking(a, b, i + 1, j + 1, cur + a[i]), key=length)
    best = MAX(best, MS_backtracking(a, b, i + 1, j, ""), key=length)
    best = MAX(best, MS_backtracking(a, b, i, j + 1, ""), key=length)
    RETURN best
"""


# Original Implementation
# def MaximalSubstring(a, b):
#     n = len(a)
#     m = len(b)
#     if n == 0 or m == 0 or a[0] != b[0]:
#         return ''
#     else:
#         return a[0] + MaximalSubstring(a[1:], b[1:])

# def caller(a, b):
#     longest = ''
#     for i in range(len(a)):
#         for j in range(len(b)):
#             if a[i] == b[j]:
#                 s = a[i] + MaximalSubstring(a[i+1:], b[j+1:])
#                 if len(s) > len(longest):
#                     longest = s
#     return longest


# Pseudocode for original
"""
FUNCTION MaximalSubstring(a, b):
    n = length of string a
    m = length of string b
    IF n == 0 OR m == 0 OR a[0] != b[0]:
        RETURN empty string
    ELSE:
        RETURN a[0] + MaximalSubstring(a[1:], b[1:])

FUNCTION caller(a, b):
    longest = empty string
    FOR i = 0 to length(a) - 1:
        FOR j = 0 to length(b) - 1:
            IF a[i] == b[j]:
                s = a[i] + MaximalSubstring(a[i+1:], b[j+1:])
                IF length(s) > length(longest):
                    longest = s
    
    RETURN longest
"""
