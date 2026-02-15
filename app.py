from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>¡Servidor funcionando!</h1><p>Proyecto SmartShop en marcha.</p>"

if __name__ == '__main__':
    app.run(debug=True)
