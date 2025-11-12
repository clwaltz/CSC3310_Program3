def MaximalSubstring(a, b, i, j, memo):
    if (i, j) in memo:
        return memo[(i, j)]
    if i >= len(a) or j >= len(b) or a[i] != b[j]:
        return ''
    else:
        result = a[i] + MaximalSubstring(a, b, i+1, j+1, memo)
        memo[(i, j)] = result
        return result

def caller(a, b):
    longest = ''
    memo = {}
    for i in range(len(a)):
        for j in range(len(b)):
            if a[i] == b[j]:
                s = MaximalSubstring(a, b, i, j, memo)
                if len(s) > len(longest):
                    longest = s
    return longest

if __name__ == "__main__":
    print(caller("orangeapple", "orapple"))

# Pseudocode
"""
FUNCTION MaximalSubstring(a, b, i, j, memo):
    IF (i, j) in memo:
        RETURN memo[(i, j)]
    IF i >= length(a) OR j >= length(b) OR a[i] != b[j]:
        RETURN empty string
    ELSE:
        result = a[i] + MaximalSubstring(a, b, i+1, j+1, memo)
        memo[(i, j)] = result
        RETURN result

FUNCTION caller(a, b):
    longest = empty string
    memo = empty dictionary
    FOR i = 0 to length(a) - 1:
        FOR j = 0 to length(b) - 1:
            IF a[i] == b[j]:
                s = MaximalSubstring(a, b, i, j, memo)
                IF length(s) > length(longest):
                    longest = s
    RETURN longest
"""
