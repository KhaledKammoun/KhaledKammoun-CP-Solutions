from bisect import bisect_left

t = int(input())
for _ in range(t):
    n, q = map(int, input().split())
    candies = list(map(int, input().split()))
    candies.sort(reverse=True)

    pref = [0] * n
    pref[0] = candies[0]
    for i in range(1, n):
        pref[i] = pref[i - 1] + candies[i]

    for _ in range(q):
        x = int(input())
        if x > pref[-1]:
            print(-1)
        else:
            print(bisect_left(pref, x) + 1)