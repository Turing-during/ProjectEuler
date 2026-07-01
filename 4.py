def is_palindrome(num):
    return str(num) == str(num)[::-1]

max = -1
for i in range(999, 99, -1):
    for j in range(999, 99, -1):
        if is_palindrome(i * j):
            if i * j > max:
                max = i * j

print(max)