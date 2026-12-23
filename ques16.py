n = list(map(int, input().split()))
choice = int(input())
if choice in n:
    print(n.index(choice))
else:
    print(-1)