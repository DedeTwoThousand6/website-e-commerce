from flask import Flask, render_template, request, redirect, url_for
from data import products, user_data, orders

app = Flask(__name__)

@app.context_processor
def inject_user():
    return dict(user=user_data)

@app.route('/')
def home():
    promos = ["Gratis Ongkir", "Cashback 50rb", "KlikMart Play Live Now!"]
    # Mengirim data 'products' agar loop {% for p in products %} di home.html jalan
    return render_template('home.html', promos=promos, products=products)

@app.route('/search')
def search():
    query = request.args.get('q', '').lower()
    sort = request.args.get('sort')
    
    # Logic filter: mencari di Nama Produk atau Kategori
    results = [p for p in products if query in p['name'].lower() or query in p['cat'].lower()]
    
    # Logic sorting harga termurah
    if sort == 'price':
        results = sorted(results, key=lambda x: x['price'])
        
    return render_template('search.html', results=results, query=query)

@app.route('/cart')
def cart():
    # Karena kita pakai LocalStorage di sisi Browser (JavaScript),
    # Python cukup mengarahkan ke halaman saja.
    return render_template('cart.html')

@app.route('/orders')
def my_orders():
    # Mengirim data 'orders' dari data.py ke HTML
    return render_template('orders.html', orders=orders)

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/play')
def play():
    return render_template('play.html')

@app.route('/checkout')
def checkout():
    return render_template('checkout.html')

if __name__ == '__main__':
    # Menjalankan server Flask
    app.run(debug=True)