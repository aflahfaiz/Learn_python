#modul 12
# Use JSON
import json
# mengubah data python menjadi teks/file agar bisa disimpan secara permanen

kontak = [
    {"nama": "Raka", "telepon": "08123456789"},
    {"nama": "Salsa", "telepon": "08987654321"}
]

with open("kontak.json", "w") as f:
    json.dump(kontak, f, indent=4)

with open("kontak.json", "r") as f:
    data_kontak = json.load(f)

for k in data_kontak:
    print(f"Nama: {k['nama']} | Telp: {k['telepon']}")
