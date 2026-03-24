# Data Produk (Menu 2, 13, 15)
products = [
    {"id": 1, "name": "Iphone 13Pro", "price": 8000000, "cat": "Handphone & Tablet", "rating": 4.5, "img": "Iphone13.jpg", "desc": "Layar AMOLED 120Hz"},
    {"id": 2, "name": "Kemeja Flanel", "price": 150000, "cat": "Fashion", "rating": 4.2, "img": "Kemeja.jpg", "desc": "Bahan katun premium"},
    {"id": 3, "name": "Air Fryer Turbo", "price": 800000, "cat": "Elektronik", "rating": 4.8, "img": "airf.jpg", "desc": "Masak tanpa minyak"},
    {"id": 4, "name": "Serum Glow", "price": 120000, "cat": "Kecantikan", "rating": 4.7, "img": "Serum.jpg", "desc": "Mencerahkan dalam 7 hari"},
    {"id": 5, "name": "Setrika Niko", "price": 120000, "cat": "Elektronik", "rating": 4.7, "img": "setrika.jpg", "desc": "Tidak merusak baju"},
    {"id": 6, "name": "Kipas Angin", "price": 150000, "cat": "Elektronik", "rating": 4.8, "img": "KipasAngin.jpg", "desc": "Anginnya super kencang"},
    {"id": 7, "name": "Kaos Kaki", "price": 50000, "cat": "Fashion", "rating": 4.9, "img": "kaoskaki.jpg", "desc": "Kaos kaki hitam putih "},
    {"id": 8, "name": "Sendal Jepit", "price": 50000, "cat": "Fashion", "rating": 4.4, "img": "sendal.jpg", "desc": "Empuk di kaki"},
    {"id": 9, "name": "Minyak Kita 1L", "price": 15000, "cat": "Rumah & Dapur", "rating": 4.5, "img": "minyak.jpg", "desc": "Minyak berkualitas"},
    {"id": 10, "name": "Parfum", "price": 1000000, "cat": "Kecantikan", "rating": 4.6, "img": "parfum.jpg", "desc": "Wangi tahan lama"},
    {"id": 11, "name": "Fanta", "price": 10000, "cat": "Food", "rating": 4.9, "img": "Fanta.jpg", "desc": "Menyegarkan Tenggorokan"},
    {"id": 12, "name": "Pop Mie", "price": 7000, "cat": "Food", "rating": 5.0, "img": "PopMie.jpg", "desc": "Rasanya nampol abis"},
    {"id": 13, "name": "Krim Malam", "price": 120000, "cat": "Kecantikan", "rating": 4.1, "img": "krim.jpg", "desc": "Mencerahkan dalam 5 hari"},
    {"id": 14, "name": "Bor Listrik", "price": 500000, "cat": "Perkakas", "rating": 4.3, "img": "Bor.jpg", "desc": "Bor super kuat"},
    {"id": 15, "name": "Mama Lemon", "price": 7000, "cat": "Rumah & Dapur", "rating": 4.4, "img": "MamaLemon.jpg", "desc": "Menghilangkan bau amis alat masak"},
    {"id": 16, "name": "Pisau", "price": 30000, "cat": "Rumah & Dapur", "rating": 4.6, "img": "Pisau.jpg", "desc": "Super tajam"},
    {"id": 17, "name": "Spatula", "price": 60000, "cat": "Rumah & Dapur", "rating": 4.6, "img": "spatula.jpg", "desc": "Baahan berkualitas"},
    {"id": 18, "name": "Topi", "price": 120000, "cat": "Fashion", "rating": 4.4, "img": "topi.jpg", "desc": "Bahan katun premium"},
    {"id": 19, "name": "Laptop ROG", "price": 30000000, "cat": "Gaming", "rating": 4.7, "img": "laptop.jpg", "desc": "Laptop yang cocok untuk gaming"},
    {"id": 20, "name": "Kompor Portable", "price": 100000, "cat": "Rumah & Dapur", "rating": 4.6, "img": "kompor2.jpg", "desc": "Kompor portable yang bisa di bawa ke mana saja"},
    {"id": 21, "name": "Soklin 5Pcs Mix", "price": 5000, "cat": "Rumah & Dapur", "rating": 4.4, "img": "soklin.jpg", "desc": "Ampuh hilangkan noda membandel"},
    {"id": 22, "name": "Jaket", "price": 150000, "cat": "Fashion", "rating": 4.3, "img": "jaket.jpg", "desc": "Menggunakan bahan premium"},
    {"id": 23, "name": "Teplon Anti Lengket", "price": 60000, "cat": "Rumah & Dapur", "rating": 4.5, "img": "teplon.jpg", "desc": "Teplon anti lengket"},
    {"id": 24, "name": "Sarden", "price": 15000, "cat": "Food", "rating": 4.8, "img": "sarden.jpg", "desc": "Sarden dengan ikan pilihan"},
    {"id": 25, "name": "Masako", "price": 10000, "cat": "Food", "rating": 4.7, "img": "masako.jpg", "desc": "Dengan kaldu ayam pilihan"},
    {"id": 26, "name": "Golda", "price": 7000, "cat": "Food", "rating": 4.8, "img": "golda.png", "desc": "Dengan kopi asli"},
    {"id": 27, "name": "Terigu 1kg", "price": 20000, "cat": "Food", "rating": 4.9, "img": "terigu.jpg", "desc": "Di buat dengan bahan bermutu"},
    {"id": 28, "name": "Blender", "price": 1000000, "cat": "Elektronik", "rating": 4.8, "img": "blender.jpg", "desc": "Pisau blender super tajam"},
    {"id": 29, "name": "Samsung A56", "price": 6000000, "cat": "Handphone & Tablet", "rating": 4.9, "img": "samsung.jpg", "desc": "Dilengkapi kamera super tajam"},
    {"id": 30, "name": "Obeng", "price": 10000, "cat": "Perkakas", "rating": 4.9, "img": "Obeng.jpg", "desc": "Bahan besi asli"},
    {"id": 31, "name": "Cimory", "price": 10000, "cat": "Food", "rating": 4.9, "img": "cimory.png", "desc": "Dengan yogurt pilihan"},
    {"id": 32, "name": "Kursi Gaming", "price": 5000000, "cat": "Gaming", "rating": 4.9, "img": "kursi.jpg", "desc": "Kursi super empuk"},
    {"id": 33, "name": "Monitoe Gaming", "price": 10000000, "cat": "Gaming", "rating": 4.9, "img": "monitor.jpg", "desc": "Layar super lebar dan jernih"},
    {"id": 34, "name": "Marjan Orange", "price": 15000, "cat": "Food", "rating": 4.9, "img": "marjan.jpg", "desc": "Sirup jeruk asli"},
    {"id": 35, "name": "Charger 25W", "price": 75000, "cat": "Elektronik", "rating": 4.9, "img": "charger.jpg", "desc": "Charger anti panas "},
    {"id": 36, "name": "Kunci  Ring Pas 12", "price": 13000, "cat": "Perkakas", "rating": 4.9, "img": "ringpas12.jpg", "desc": "kunci pas 12 "},
    {"id": 37, "name": "Kunci L", "price": 7000, "cat": "Perkakas", "rating": 4.9, "img": "kunci.jpg", "desc": "Kunci L mini "},
    {"id": 39, "name": "Foco Pad", "price": 7000000, "cat": "Elektronik", "rating": 4.9, "img": "pocopad.jpg", "desc": "Dengan layar amoled "},
    {"id": 40, "name": "Khaf", "price": 40000, "cat": "Elektronik", "rating": 4.9, "img": "khaf.jpg", "desc": "Charger anti panas "},
    {"id": 41, "name": "Toner", "price": 70000, "cat": "Elektronik", "rating": 4.9, "img": "toner.png", "desc": "Toner pembersih wajah "},
    {"id": 42, "name": "Kaos Kaki Lari", "price": 50000, "cat": "Fashion", "rating": 4.9, "img": "kaoslari.jpg", "desc": "Kaos kaki lari "},

]

# Data User (Menu 6, 8, 10, 17)
user_data = {
    "name": "Budi Santoso",
    "email": "budi@klikmart.com",
    "saldo": 1500000,
    "points": 2500,
    "alamat": "Jl. Merdeka No. 10, Jakarta Pusat",
    "wishlist": [1, 3],
}

# Riwayat Pesanan (Menu 7, 9)
orders = [
    {"id": "KM-9921", "item": "Smartphone X1", "status": "Dikirim", "date": "2023-11-20", "review": False},
    {"id": "KM-8810", "item": "Kaos Polos", "status": "Selesai", "date": "2023-10-15", "review": True},
]