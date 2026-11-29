import random
print('Calculator')
doing=True
while doing:
    print('MENU')
    print('Addition (1), Subtraction (2), Multiplication (3), Division (4), Raising to degrees(5), Secret combination (6), Random numbers(7), Rounding(8), Exit(9)')
    opt=input('Enter your option:')
    if opt == '1':
        try:
            a=int(input('Enter a number: '))
            b=int(input('Enter another number: '))
            print(a+b)
        except ValueError as err:
            print(f'You must enter a number! You have this error: {err}')
    elif opt == '2':
        try:
            a=int(input('Enter a number: '))
            b=int(input('Enter another number: '))
            print(a-b)
        except ValueError as err:
            print(f'You must enter a number! You have this error: {err}')
    elif opt == '3':
        try:
            a=int(input('Enter a number: '))
            b=int(input('Enter another number: '))
            print(a*b)
        except ValueError as err:
            print(f'You must enter a number! You have this error: {err}')
    elif opt == '4':
        try:
            a=int(input('Enter a number: '))
            b=int(input('Enter another number: '))
            print(a/b)
        except (ValueError, ZeroDivisionError) as err:
            print(f'You have this error: {err}')
    elif opt == '5':
        try:
            a=int(input('Enter a number: '))
            b=int(input('Enter max degree number: '))
            def raise_to_the_degrees(number, maxdegree):
                i = 0
                for _ in range(maxdegree):
                    yield number ** i
                    i += 1
            res = raise_to_the_degrees(17, 200)
            print(res)
            for _ in res:
                print(_)
        except ValueError as err:
            print(f'You must enter a number! You have this error: {err}')
    elif opt == '6':
        a=input('Enter the first secret word: ')
        b=input('Enter the second secret word: ')
        if a=='Добрий день' and b=='Привіт':
            a=2
            b=12
            print(f'The value of this combination is {a+b}. Remember this rule!')
        else:
            print('Those are not secret words! Try different ones or choose another option.')
    elif opt == '7':
        a=random.randint(1,1000)
        b=random.randint(1,1000)
        print(f'We have chosen the numbers. First number is {a}. Second number is {b}.')
        print(f'Addition: {a+b}')
        print(f'Subtraction: {a-b}')
        print(f'Multiplication: {a*b}')
        print(f'Division: {a/b}')
    elif opt == '8':
        try:
            a=float(input('Enter the number for rounding: '))
            print(f'The rounded number is {round(a)}.')
        except ValueError as err:
            print(f'You must enter a number! You have this error: {err}')
    elif opt == '9':
        doing=False
    else:
        print('Invalid option!')