#1
for son in range(1,21,1):
    print(son)
    if son==15:
        break
#2
sonlari=input("Son kiriting: ")
for son in sonlari:
    son = int(son)
    if son > 0:
        print(son, "musbat")
#3
a=input("text kiring")
j="aeiouAEIOU"
for son in a:
    if son in j:
        print(son)
#4
a=int(input("son kiriting"))
for i in range(a,-1,-1):
    if i%7==0 :
        print(i)
        break
#5
a=int(input("5,4,3,2,1,0,-1,-2,-3,-4,-5"))
for u in a:
    if son>0:
        print(son)
    else:
        continue
    print("yuqoridagi sonlar faqat musbar")    
    