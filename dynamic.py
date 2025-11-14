def dynamic(a, b):
    n, m = len(a), len(b)
    dp = [[""] * (m+1) for _ in range(n+1)]
    longest = ""
    
    for i in range(1, n+1):
        for j in range(1, m+1):
            if a[i-1] == b[j-1]:
                dp[i][j] = dp[i-1][j-1] + a[i - 1]
                if len(dp[i][j]) > len(longest):
                    longest = dp[i][j]
    return longest

if __name__ == "__main__":
    print(dynamic("orangeapple", "orapple"))
