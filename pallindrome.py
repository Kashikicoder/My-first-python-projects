n=int(input("enter no:"))
r=0
x=n
while x>0:
  rev=x%10
  r=r*10+rev
  x//=10
print(f"it reverse: {r}")
if r==n:
  print("pallindrome no")
else:
  print("normal no")
