found = False
n = 1

while not found:
    num = int((n / 2) * (n+1))
    divs = 0

    for i in range(1, num+1):
        if num % i == 0:
            divs += 1
    
    if divs > 500:
        found = True
    
    n += 1

print(num)