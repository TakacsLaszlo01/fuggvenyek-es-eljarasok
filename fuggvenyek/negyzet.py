import math
def negyzet_atlo(hossz):
    atlo = math.sqrt(2) * hossz
    return round(atlo, 4)

def negyzet_kerulet(hossz):
    return 4 * hossz

def negyzet_terulet(hossz):
    return hossz ** 2

a = float(input("Adja meg egy négyzet oldalhosszát: "))
b = float(input("Adja meg egy másik négyzet oldalhosszát: "))

kerulet = negyzet_kerulet(a)
print(f"Az első négyzet kerülete {kerulet} cm.")

terulet = negyzet_terulet(b)
print(f"A második négyzet területe {terulet} cm2.")

atlo_kulonbseg = negyzet_atlo(b) - negyzet_atlo(a)
if atlo_kulonbseg > 0:
    print(f"A második átló {atlo_kulonbseg} cm-rel nagyobb.")
elif atlo_kulonbseg < 0:
    print(f"Az első átló {atlo_kulonbseg:.4f} cm-rel nagyobb.")
else:
    print("A két átló egyenlő.")