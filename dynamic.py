def dynamic(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m+1) for _ in range(n+1)]
    max_len = 0
    end_pos = 0
    
    for i in range(1, n+1):
        for j in range(1, m+1):
            if a[i-1] == b[j-1]:
                dp[i][j] = 1 + dp[i-1][j-1]
                if dp[i][j] > max_len:
                    max_len = dp[i][j]
                    end_pos = i
            else:
                dp[i][j] = 0
    return a[end_pos-max_len:end_pos]

if __name__ == "__main__":
    print(dynamic("orangeapple", "orapple"))

# Pseudocode
"""
FUNCTION dynamic(a, b):
    n = length of string a
    m = length of string b
    dp = 2D array of size (n+1) x (m+1), initialized to 0
    max_len = 0
    end_pos = 0
    
    FOR i = 1 to n:
        FOR j = 1 to m:
            IF a[i-1] == b[j-1]:
                dp[i][j] = 1 + dp[i-1][j-1]
                IF dp[i][j] > max_len:
                    max_len = dp[i][j]
                    end_pos = i
            ELSE:
                dp[i][j] = 0
    
    RETURN substring of a from (end_pos - max_len) to end_pos
"""
