n = int(input("Enter a number"))
 
num = int(n) 
rev=0

while num > 0:
    rev = rev *10
    rev = rev + num % 10
    num = num//10
if n == rev:
    print("number is palindrome")
else:
    print("Number is not a palindrome")
