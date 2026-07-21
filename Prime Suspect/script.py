p = 8089
g = 823
A = 1228
B = 6820

for a in range(1, p):
    if pow(g, a, p) == A:
        print("Recovered a =", a)

        shared = pow(B, a, p)
        print("Shared secret =", shared)
