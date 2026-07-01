n = 600851475143
i = 2
largest = -1

while i**2 <= n:
    while n % i == 0:
        largest = i
        n //= i
    i += 1

if n > 1:
    largest = n

print(largest)