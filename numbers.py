while True:
    try:
        n=int(input("eded:"))
        break
    except ValueError:
        print("tam eded daxiil etmtk")

a=[]
for i in range(1,n+1):
    a.append(i*i)
    print (a)
b=[]
for i in range(1,n+1):
    if i%3==0 and i%5!=0:
        b.append(i)
        print(b)
c=[]
for i in range(1,n+1):
    setr=[]
    for j in range(1,n+1):
        setr.append(i*j)
        c.append(setr)
        print(c)
