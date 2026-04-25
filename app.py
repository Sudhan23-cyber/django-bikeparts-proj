from flask import Flask, render_template

app = Flask(__name__)

products = [
    {"name": "Bike Chain", "price": 500, "desc": "Durable chain"},
    {"name": "Brake Pads", "price": 300, "desc": "High quality pads"},
    {"name": "Helmet", "price": 1500, "desc": "Safety helmet"}
]

@app.route('/')
def home():
    return render_template('index.html', products=products)

if __name__ == '__main__':
    app.run(debug=True)