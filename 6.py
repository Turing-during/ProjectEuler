sum_squares = 0

for i in range(1, 101):
    sum_squares += i ** 2

difference = sum_squares - ((100 * 101) // 2)**2

print(difference)