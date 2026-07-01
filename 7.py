n = 1000000
prime = [True for i in range(n+1)]

p = 2

while p**2 <= n:
    if prime[p]:
        for i in range(p**2, n+1, p):
            prime[i] = False
    p += 1

primes = []
for p in range(2, n+1):
    if prime[p]:
        primes.append(p)

print(primes[10000])