L = input().split(',')
longest = L[0]

for word in L:
    if len(word) >= len(longest):
        longest = word

print(longest)