def cek_suhu(suhu):
    if suhu >= 30:
        return "Panas"
    else:
        return "Sejuk"

print("Hello GitHub!")
print("Suhu 32 derajat:", cek_suhu(32))
print("Suhu 15 derajat:", cek_suhu(15))