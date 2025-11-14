def MS_backtracking_memoized(a, b, i = 0, j = 0, cur = "", memo=None):
    if memo is None:
        memo = {}

    key = (i, j, cur)

    if key in memo:
        return memo[key]
    
    if i == len(a) or j == len(b):
        memo[key] = cur
        return cur
    
    best = cur
    if a[i] == b[j]:
        best = max(best, MS_backtracking_memoized(a, b, i + 1, j + 1, cur + a[i], memo), key=len)
    best = max(best, MS_backtracking_memoized(a, b, i + 1, j, "", memo), key=len)
    best = max(best, MS_backtracking_memoized(a, b, i, j + 1, "", memo), key=len)

    memo[key] = best
    return best

if __name__ == "__main__":
    print(MS_backtracking_memoized("orangeapple", "orapple"))
