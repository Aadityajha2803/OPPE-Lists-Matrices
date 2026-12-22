#Accept a positive integer n as input and 
# print the list of first n positive integers as output

a = int(input("Enter your input: "))
b = []
i = 1
while i <= a:
    b.append(i)
    i += 1
print(b)
