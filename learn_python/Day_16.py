# #Modul 11 OOP lanjutan(Inheritance / pewarisan Class) 
class Karyawan:
    def __init__(self, nama, gaji):
        self.nama = nama
        self.gaji = gaji

    def info(self):
        return f"{self.nama} - Gaji: Rp {self.gaji}"

class Manager(Karyawan):
    def __init__(self, nama, gaji, bonus):
        super().__init__(nama, gaji)
        self.bonus = bonus

    def info(self):
        return f"{self.nama} (Manager) - Total: Rp {self.gaji + self.bonus}"

k1 = Karyawan("Budi", 5000000)
m1 = Manager("Siti", 8000000, 2000000)
print(k1.info())
print(m1.info())

class AkunBank:
    def __init__(self, pemilik, saldo):
        self.pemilik = pemilik
        self.saldo = saldo

    def tarik(self, jumlah):
        if jumlah <= self.saldo:
            self.saldo -= jumlah
            return f"Penarikan Rp {jumlah} berhasil. Sisa saldo: Rp {self.saldo}"
        else:
            return "Saldo tidak mencukupi!"

class AkunBisnis(AkunBank):
    def __init__(self, pemilik, saldo, biaya_admin):
        super().__init__(pemilik, saldo)
        self.biaya_admin = biaya_admin

    def tarik(self, jumlah):
        total = jumlah +self.biaya_admin
        if total <= self.saldo:
            self.saldo -= total
            return f"Penarikan Rp {jumlah} (+ admin Rp {self.biaya_admin}) berhasil. Sisa saldo : Rp {self.saldo}"
        else:
            return "Saldo tidak mencukupi!"

ab1 = AkunBank("Andi", 100000)
ab2 = AkunBisnis("Toko Maju", 100000, 5000)
print(ab1.tarik(40000))
print(ab2.tarik(90000))
print(ab2.tarik(10000))

# # False
# class AkunBank:
#     def __init__(self, pemilik, saldo):
#         self.pemilik = pemilik
#         self.saldo = saldo

#     def tarik(jumlah, saldo):
#         if jumlah <= saldo:
#             return f"Penarikan Rp {jumlah} berhasil berhasil. Sisa saldo: Rp {saldo}"
#         else:
#             return "Saldo tidak mencukupi!"

# class AkunBisnis(AkunBank):
#     def __init__(self, pemilik, saldo, biaya_admin):
#         self.biaya_admin = biaya_admin
#         self.tarik = jumlah + biaya_admin
#         if self.tarik <= self.saldo:
#             return f"Penarikan Rp {jumlah} (+ admin Rp {biaya_admin}) berhasil. Sisa saldo : Rp {saldo}"
#         else:
#             return "Saldo tidak mencukupi!"

# ab1 = AkunBank("Andi", 100000, 40000)
# ab2 = AkunBisnis("Toko Maju", 100000, 5000, 90000, 10000 )
# print(ab1.info())
# print(ab2.info())
# coba cek