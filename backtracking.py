def MaximalSubstring(a, b):
    n = len(a)
    m = len(b)
    s = ''
    if n == 0 or m == 0 or a[0] != b[0]:
        return ''
    else:
        return a[0] + MaximalSubstring(a[1:], b[1:])

def caller(a, b):
    longest = ''
    for i in range(len(a)):
        for j in range(len(b)):
            if a[i] == b[j]:
                s = a[i] + MaximalSubstring(a[i+1:], b[j+1:])
                if len(s) > len(longest):
                    longest = s
    return longest

print(caller("apple", "banana"))