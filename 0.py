sum = 0
for i in range(1, 741001):
    square = i**2
    if square % 2 !=0:
        sum += square

print(sum)