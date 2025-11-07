def MaximalSubstring(a, b, i, j, memo):
    s = ''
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

print(caller("orangeapple", "orapple"))