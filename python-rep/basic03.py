#1. Write FizzBuzz 1..30 using for + if/elif/else
for i in range(1,31):
    if i%15==0:
        print("FizzBuzz", end="")
    elif i%5==0:
        print("Fizz", end="")
    elif i%3==0:
        print("Buzz", end="")
    else:
        print(i, end="")
#2. Rewrite the same using while with a manual counter
i=30
while i > 0:
    if i%15==0:
        print("FizzBuzz", end="")
    elif i%5==0:
        print("Fizz", end="")
    elif i%3==0:
        print("Buzz", end="")
    else:
        print(i, end="")
    i-=1
#3. Search a list for a number: use for...break...else to print 'not found' only when no break happened
sent_one = "hi there i am thanmai meher can you please help me with your name"
sent_list = sent_one.split(" ")
for i in sent_one.split(" "):
    if i=='thanmai':
        print(f"i found name: {i}")
        break
    print("not found")
#4. Test truthiness: bool(0), bool(''), bool([]), bool(None), bool('0'), bool([0])
print(bool(0))
print(bool(1))
print(bool(''))
print(bool([]))
print(bool(None))
print(bool('0'))
print(bool('1'))
bool([0])
name = ''
username = name or 'guest'
print(username)
for v in [0, '', [], None, '0', [0], 0.0, {}, ' ', 'False']:
    print(repr(v), '->', bool(v))
#5. Use enumerate(list, start=1) and range(10, 0, -2)
mylist=[]
for i in range(10,0,-2):
    mylist.append(i)
for i,j in enumerate(mylist):
    print(i,':',j)

for i,j in enumerate(range(1,11), start=1):
    print(i,':',j)