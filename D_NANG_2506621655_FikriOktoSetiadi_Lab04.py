try: 
    file_input = input("Masukkan file yang akan diencode: ")
    with open(file_input, "r", encoding='utf-8', errors='ignore') as file:
        file = file.read()
except FileNotFoundError:
    print("File tidak ditemukan")
biner = ""
for line in file:
    for char in line:
        if char == '\u200b':
            biner += "0"
        elif char == '\u200c':
            biner += "1"
listbiner = []
for i in range(0,len(biner), 8):
    byte = biner[i:i+8]
    if len(byte) == 8 :
        listbiner.append(byte)
pesan = ""
for byte in listbiner:
    pesan += chr(int(byte,2))
    
if pesan == "":
    print("Pesan tersembunyi: Tidak ada pesan tersembunyi dalam file ini!")
else:
    print(f"Pesan tersembunyi: {pesan}")


        
    
