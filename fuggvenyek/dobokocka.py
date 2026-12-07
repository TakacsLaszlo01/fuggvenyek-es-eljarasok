import random
def kockadobas():
    return random.randint(1,6)

tipp = int(input("Tippeljen 1 és 6 között egy számot: "))
while tipp < 1 or tipp > 6:
    tipp = int(input("Tippeljen 1 és 6 között egy számot: "))

dobas = kockadobas()
if tipp == dobas:
    print("Helyesen tippelt!")
else:
    print(f"Rosszul tippelt! A valódi eredmény a(z) {dobas} volt!")