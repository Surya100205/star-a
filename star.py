'''a=[10,20,30,40,50]
print(a)
print(*a)'''

'''a=(10,20,30,40,50)
print(a)
print(*a)'''

'''a={10,20,30,40,50}
print(a)
print(*a)'''

'''a={"year":2026,"month":"may"}
print(a)
print(*a)'''
   
'''a="codegnan"
print(a)
print(*a)'''

'''a,b,c=1,2,3,4,5,6,7,8
print(a)
print(b)
print(c)'''#error

'''a,b,c=1,2,3
print(a)
print(b)
print(c)'''

'''a,*b,c=1,2,3,4,5,6,7,8
print(a)
print(*b)
print(c)'''


'''a,b,c="codegnan"
print(a)
print(b)
print(c)'''

'''a,b,c="cod"
print(a)
print(b)
print(c)'''

'''a,*b,c="codegnan"
print(a)
print(*b)
print(c)'''

'''*a,b,c="codegnan"
print(*a)
print(b)
print(c)'''


'''while TRUE:
    def operation():
        a=int(input("enter no a"))
        b=int(input("enter no b"))
        option=int(input("option"))
        if option==1:
            print("addition:".a+b)
        elif option==2:
            print("sub:",a-b)
        elif option==3:
            print("mul:",a*b)
        else:
            print("Invalid")
    operation()'''


'''while True:
    def add():
        print(a+b)
    def sub():
        print(a-b)
    def mul():
        print(a*b)
    a=int(input("a value"))
    b=int(input("b value"))
    option=int(input("enter the value 1.addd 2.sub 3.mul"))
    if option==1:
        add()
    elif option==2:
        sub()
    elif option==3:
        mul()
    else:
        print("invalid")'''


'''def bill():
    total=int(input("enter total persons"))
    amt=int(input("enter amt"))
    split=amt//total
    print("perhead bill is :",split)
bill()'''

'''def bill():
    total=int(input("enter total persons"))
    amt=int(input("enter amt"))
    split=amt//total
    print("per head bill is {} ".format(split))
    print(f"perhead bill is {split}")
bill()'''
    

#variable length args
'''variable lengh=th arg are stored in tuples and stored in star'''



'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6,7)
b=[4,5,6,7,8,9]
check(*b)
c={7,8,9,10}
check(*c)
d={"name":"pooja","city":"vja"}
check(*d)'''

'''def check1(*a):
    d=2
    print(a)
    print(type(a))
    for i in a:
        d=d+i
        print(d)
check1()
check1(2,3,4,5,6,7)
check1(1,3,4,2.3,4.5)
check1(4,5,2,3,2.3,4.2,"poojaa")'''



'''print(max(6,7,8,9,11,29,12))
print(max(2,4,5,6,7,8))'''



