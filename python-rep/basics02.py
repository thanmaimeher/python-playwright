#1
a=[1,2]
b=a
b.append(3)
print(a)
#2
c=a.copy()
c.append(4)
print(a,c)
#3. t=(1,2); try t[0]=9 and catch TypeError
t=(1,2)
try:
    t[0]=9
except TypeError as e:
    print('we would get:', e)
#4. x=256; y=256; print(x is y); x=1000; y=1000; print(x is y) (run in a script and in REPL) - small-int caching
x=256
y=256
print(id(x), id(y))
print(x is y)
print(x==y)