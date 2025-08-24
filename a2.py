a = (1,2,3,2,1,8,9,5)
def palindrome(b):
    l = len(b)-1
    s = 0
    while(s<l):
        if (b[s]!=b[l]):
            return False
        s+=1
        l-=1
    return True
if (palindrome(a)):
    print("the tuple is palindrome")

else:
    print("the tuple is not a palindrome")