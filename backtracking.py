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