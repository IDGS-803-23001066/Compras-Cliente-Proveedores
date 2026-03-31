from flask import Flask, render_template
from config import DevelopmentConfig
from models import db
from flask_wtf.csrf import CSRFProtect

# 🔷 IMPORTAR BLUEPRINTS
from proveedores.routes import proveedores_bp
from compras import compras_bp
from clientes import clientes_bp
from insumos import insumos_bp

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

db.init_app(app)

csrf = CSRFProtect(app)

# 🔷 REGISTRAR MÓDULOS
app.register_blueprint(proveedores_bp)
app.register_blueprint(compras_bp)
app.register_blueprint(clientes_bp)
app.register_blueprint(insumos_bp)

@app.route('/')
def inicio():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)