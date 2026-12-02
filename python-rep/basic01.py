myvalues=   {
        'name':'Price',
        'age':30,
        'salary':7500.5,
        'active':True
    }
for i,j in myvalues.items():
    print(f'{i}:', type(j), id(j) )
#Format: print(f'{name:>10}|{salary:,.2f}|{age:05d}') - try :<10, :^10, :,.2f, :05d
name = 'Price'
print(f'{name:^20}')
print(f'{myvalues['salary']:,.2}')
print(f'{myvalues['age']:05d}')
try:
    print('5'+5)
except TypeError as e:
    print('TypeError:', e)
print('5'*3)


name = 'Price'
age = 30
salary = 75000.5
active = True

# step 2: type and id of each VALUE
for label, value in {'name': name, 'age': age, 'salary': salary, 'active': active}.items():
    print(f'{label:<8}{type(value).__name__:<6}{id(value)}')

# step 4 (moved earlier): f-string formatting
print(f'{name:>10}|{salary:,.2f}|{age:05d}')

# step 3: rebind and watch type and id change
print(type(age), id(age))
age = 'thirty'
print(type(age), id(age))

# step 5: strong typing
try:
    print('5' + 5)
except TypeError as e:
    print('TypeError:', e)
print('5' * 3)