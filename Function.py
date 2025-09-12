#Filter function in python
c = [1,2,3,4,5,6,7,8,9,10]
m = filter(lambda x: x%2!=0,c)
print(m)
print(list(m))


v = ["gaurav","mufeed","ashish","adi","jitu"]
g = filter(lambda x:len(x)>4,v)
print(list(g))



c = [1,2,3,5,6,7,8,9,10]
v = sum(c)/len(c)
m = filter(lambda x:x>v,c)
print(list(m))



#Lambda in Python
x = lambda x:all(x%i != 0 for i in range(2,int(x**0.5)+1)) and x>1
s = lambda t:sum(t)/len(t)
m = [34,54,3,57,4]
print(s(m))

c  = lambda x,y:x+y
print(c(45,65))


m = lambda a,b,c: a==b==c
if m ==True:
    print("this is trangle")
else:
    print("not trangle")
print(m(34,43,54))


# Nested function
def outer(x):
    print("this is outer function")
    def inner():
        print("this is inner function")
    inner()
outer(9)

# Nested function with values
def login(pas):
    print("enter inner function")
    def ins(val):
        if (val == pas):
            print("you enter successfully")
        else:
            print(" not enter recheck your pass")
    return ins
v = login(123)
print(v(987))


# Nested function with values
def st(key):
    def nn(k):
        if(k<key):
            print("you are access")
        else:
            print("not access change value")
    return nn
b = st(89)
print(b(8))

# Nested function with values
def cha(n):
    def m(v):
        if(v %2 !=0)and (n%2 !=0):
            print("odd number")
        else:
            print("even number")
    return m
c = cha(88)
print(c(12))



# 1. EVEN and odd number find
def s():
    num = int(input("enter your number"))
    if num%2 == 0:
        print("this is even number")
    else:
        print("this is odd number")
s()

#2. positive and negative number find
def t():
    num = int(input("enter your neg and postive and zero"))
    if num >0:
        print("this is postive number")
    elif num == 0:
        print("this is zero equal")
    else:
        print("this is negative number")
t()

#3. able for vote and not able for vote
def vote(age):
    if age<18:
        print("you are not able for vote")
    else:
        print("you are able for vote") 
 

#4.  number is between 1 to 100
def ran(rang):
    if rang >=100:
        print("you are in not range")
    else:
        print("you are  in range")
ran(56)



#5. year is leap and not
def m():
    year = int(input("enter year"))
    if year%4 == 0:
        print("this is leap year")
    else:
        print("this is not leap year")
m()

#6. give the grade according to number
def ll():
    let = int(input("enter your number between 0 to 100"))
    if let>=80:
        print("A + grade")
    elif let>=60:
        print("B + grade")
    elif let>=48:
        print("C +grade")
    else:
        print("fail and e grade")
ll()
          


#7. password check 
def pas():
    pas  = int(input("enter your pass"))
    val = 56
    if pas == val:
        print("access grantrd")
    else:
        print("not access")
pas()

#8. even and odd and also divilble
def nm(num):
    if num%2 ==0 and num%5==0:
        print("this is evene and divsilble")

    else:
        print("this is odd number")
nm(78)
   

#9. find the triangle yes and not
def tra(a,b,c):
    if a==b and b==c and c==a:
        print("this is triangle")
    else:
        print("this is not triangle")

tra(4,5,6)
