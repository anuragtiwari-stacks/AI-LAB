for n in range(1, 1000):
    s = sum(int(d)**3 for d in str(n))
    if s == n:
        print(n)
