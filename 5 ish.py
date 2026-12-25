def find_product(**kwargs):
    return sum(1 for narx in kwargs.values() if narx > 100000)

print(find_product(telefon=2500000, sichqoncha=80000,
                   klaviatura=150000, daftar=5000)) 