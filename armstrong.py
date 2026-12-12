n=int(input("enter a number"))

nod = len(str(n))

num = n

total = 0

while num > 0:
    id = num % 10
    total = total + (id ** nod)
    num =  num // 10


if total == n:
    print("Armstrong")
else:
    print("Not an armstrong")