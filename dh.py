import secrets

p = 23
g = 5

a = secrets.randbelow(p)
A = pow(g, a, p)

b = secrets.randbelow(p)
B = pow(g, b, p)

shared_A = pow(B, a, p)
shared_B = pow(A, b, p)

print("Alice public key:", A)
print("Bob public key:", B)
print("Shared secret (Alice):", shared_A)
print("Shared secret (Bob):", shared_B)
