name = input("enter your name:")
print(type(name))
n=int(input("enter a number: "))
print(type(n))
try:
    n=int(input("enter number: "))
except ValueError as e:
    print(e)
while True:
    try:
        n = int(input("enter number: "))
        break
    except ValueError as e:
        print(e)
        continue