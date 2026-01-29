s=input()
t="" 
for i in s:
    if i.isalnum():
        t+=i.lower()
if t==t[::-1]:
    print("True")
else:
    print("False")