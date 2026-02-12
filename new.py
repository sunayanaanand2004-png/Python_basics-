from collections import Counter

def can_trim_hedge(n, a, b, m, scissors):
    for i in range(n):
        if b[i] > a[i]:
            return "NO"

    scissor_count = Counter(scissors)
    operations = []

    for i in range(n):
        if a[i] > b[i]:
            operations.append((b[i], i))

    operations.sort(reverse=True)

    used = [False] * n

    for h, idx in operations:
        if used[idx]:
            continue

        if scissor_count[h] == 0:
            return "NO"
        scissor_count[h] -= 1

        i = idx
        while i >= 0 and b[i] == h and a[i] > b[i] and not used[i]:
            used[i] = True
            i -= 1
        i = idx + 1
        while i < n and b[i] == h and a[i] > b[i] and not used[i]:
            used[i] = True
            i += 1

    return "YES"

# INPUT READING
n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
m = int(input())
scissors = list(map(int, input().split()))

# FINAL OUTPUT
print(can_trim_hedge(n, a, b, m, scissors))