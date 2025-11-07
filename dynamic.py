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





def dynamic(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m+1) for _ in range(n+1)]
    
    for i in range(1, n+1):
        for j in range(1, m+1):
            if a[i-1] == b[j-1]:
                dp[i][j] = 1 + dp[i-1][j-1]

# print(caller("orangeapple", "orapple"))
print(dynamic("abcde", "ace"))