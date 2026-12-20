list=[10,20,30,40]
print(list)

n=int(input("konsa no dena hai:"))
if n>=0 and n<=len(list):
    list.insert(n,100)
    print(list)
else:
    print("invalid index")
