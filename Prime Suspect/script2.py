p = 8089
g = 823
A = 1228
B = 6820

for a in range(p):
    if pow(g, a, p) == A:
        print("Found private exponent:", a)

        shared_secret = pow(B, a, p)
        print("Shared secret:", shared_secret)
        break
