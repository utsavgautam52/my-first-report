print("hello, world")
age=10
print(age)
print(type(age))
age="sixteen"
print(age)
print(type(age))
a,b,c=10,20,30
print(a,b,c)
a,b,c=10,20,30
print(a,b,c)
a=b=c=10
print(a,b,c)
a=b=c="sixteen"
print(a,b,c)
a=20
print("first assigned value:",a)
a=40
print("variable is re-initialised, now value is :",a)
a=0.12e-2
print(a)
a=3+5j
b=2-5.5j
c=3+10.5j
print(a)
print(b)
print(c)
print()
print(a+b)
print(b+c)
print(a+c)
print(a*c)
print(a/b)
a=""
a=bool(a)
print(type(a))
print(a)
a=True
b=False
print(a)
print(b)
print(a+a)
print(a+b)
print(b+b)
a=None
print(a)
print(type(a))
s1="""this 
is 
 a 
  string"""
s2='world'
s3="""this is 
a multi line
 string"""
s4='''this is
 also a multi line
   string'''
print(s1)
print(s2)
print(s3)
print(s4)
x=[10,20,100,40,15]
y=bytes(x)
print(y[0])
print(y[1])
print(y[2])
print(y[3])
print(y[4])
x=[10,20,100,40,15]
y=bytes(x)
for a in y:
    print(a)
a=range(10, 2, -1)
print(a)
for x in a:
    print(x)


