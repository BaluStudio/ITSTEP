def raise_to_the_degrees(number, maxdegree):
    i = 0
    for _ in range(maxdegree):
        yield number**i
        i += 1
result=raise_to_the_degrees(3,500)
for _ in result:
    print(_)