"""
Lab 01 - Spiral Poligon Bergradasi

Program ini menggambar spiral yang tersusun dari n-sisi (poligon)
dengan panjang garis yang bertambah setiap langkah, serta gradasi warna
dari warna awal (r1,g1,b1) ke warna akhir (r2,g2,b2).
"""

import turtle

# --- Konfigurasi awal turtle ----
turtle.shape('turtle')
turtle.title('Lab 01')
turtle.speed(0)
turtle.setup(width=750, height=750)
turtle.colormode(255)

# === Menerima input dari user ---

n = int(turtle.textinput("Lab 01",
    "the number of polygon sides for the spiral: "))
r1 = int(turtle.textinput("Lab 01","The red value for the first color: "))
g1 = int(turtle.textinput("Lab 01","The green value for the first color: "))
b1 = int(turtle.textinput("Lab 01","The blue value for the first color: "))

r2 = int(turtle.textinput("Lab 01", "The red value for the second color: "))
g2 = int(turtle.textinput("Lab 01","The green value for the second color: "))
b2 = int(turtle.textinput("Lab 01","The blue value for the second color: "))


# TODO: membuat text input untuk r1,g1,b1 dan r2,g2,b2.

# TIPS: Untuk memudahkan testing, anda bisa memberikan nilai default secara manual (hardcode)
#       misalnya r1=1, g1=0, b1=0 untuk merah; r2=0, g2=0, b2=1 untuk biru,
#       sehingga tidak perlu memasukkan input setiap kali program dijalankan.
#       Jika sudah yakin, kembalikan ke turtle.textinput() agar nilai bisa diisi secara dinamis.

# r1 = ...  # Teks: "The red value for the first color (between 0-255): "
# g1 = ...
# b1 = ...

# r2 = ...  # Teks: "The red value for the second color (between 0-255): "
# g2 = ...
# b2 = ...

# --- Parameter Spiral ---

# TODO: Mengisi nilai dari variable berdasarkan ketentuan soal
layer       = 50 * n     # jumlah putaran pada spiral
line_length = 1     # panjang garis saat ini, akan bertambah setiap langkah

# --- Nilai warna RGB saat ini ---
# note: Nilai dari r, g, dan b akan berubah dari warna pertama (r1,g1,b1) hingga akhirnya menjadi warna akhir (r2,g2,b2)

# TODO: mengisi nilai r, g, b dengan variabel yang tepat
r = r1
g = g1
b = b1
# --- Besaran perubahan warna per layer ---

# TODO: Hitung nilai increment (pertambahan warna per layer)
r_inc = (r2-r1)/layer
g_inc = (g2-g1)/layer
b_inc = (b2-b1)/layer
turtle.pendown()

# TODO: Menggambar spiral
for layer in range(layer):

    turtle.color(round(r),round(g),round(b)) # Mengatur warna garis

    # Menggambar polygo
    turtle.forward(line_length*layer)
    turtle.left(360/n)
    
    
    # Menambahkan nilai increment pada nilai warna saat ini
    r += r_inc
    g += g_inc
    b += b_inc
    

turtle.exitonclick() # Klik layar jendela untuk keluar