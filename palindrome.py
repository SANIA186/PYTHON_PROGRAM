def palindrome(n,rev=0):
    if n==0:
        return rev 
    else:
        digit =n%10
        rev =rev*10+ digit
        
        return palindrome(n//10,rev)
num = int(input("enter a number:"))
if num == palindrome(num):
    print("Palindrome")
else:
    print("Not a Palindrome")

    





