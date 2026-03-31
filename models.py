from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# 🔷 PROVEEDORES
class Proveedor(db.Model):
    __tablename__ = 'proveedores'

    idProveedor = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    telefono = db.Column(db.String(20))
    direccion = db.Column(db.String(200))
    estado = db.Column(db.String(20), default='activo')


# 🔷 COMPRAS
class Compra(db.Model):
    __tablename__ = 'compras'

    idCompra = db.Column(db.Integer, primary_key=True)
    idProveedor = db.Column(db.Integer, db.ForeignKey('proveedores.idProveedor'))
    fecha = db.Column(db.Date)

    proveedor = db.relationship('Proveedor')
    detalles = db.relationship('DetalleCompra', backref='compra')

    # 🔥 AQUÍ VA (dentro de la clase)
    @property
    def total(self):
        return sum(d.cantidad * d.precio for d in self.detalles)


class DetalleCompra(db.Model):
    __tablename__ = 'detalleCompra'

    idDetalleCompra = db.Column(db.Integer, primary_key=True)
    idCompra = db.Column(db.Integer, db.ForeignKey('compras.idCompra'))
    idInsumo = db.Column(db.Integer, db.ForeignKey('insumos.idInsumo'))
    cantidad = db.Column(db.Float)
    precio = db.Column(db.Float)

    # 🔥 PARA MOSTRAR NOMBRE
    insumo = db.relationship('Insumo')


# 🔷 INSUMOS
class Insumo(db.Model):
    __tablename__ = 'insumos'

    idInsumo = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), unique=True, nullable=False)
    unidadCompra = db.Column(db.String(50), nullable=False)
    unidadMinima = db.Column(db.String(50), nullable=False)
    merma = db.Column(db.Float, default=0)
    stock = db.Column(db.Float, default=0)
    estado = db.Column(db.String(20), default='activo')


# 🔷 RELACIÓN
class ProveedorInsumo(db.Model):
    __tablename__ = 'proveedor_insumo'

    idProveedorInsumo = db.Column(db.Integer, primary_key=True)
    idProveedor = db.Column(db.Integer, db.ForeignKey('proveedores.idProveedor'))
    idInsumo = db.Column(db.Integer, db.ForeignKey('insumos.idInsumo'))
    precioReferencia = db.Column(db.Float)

    insumo = db.relationship('Insumo')
    proveedor = db.relationship('Proveedor')


    # 🔷 CLIENTES (CRM)
class Persona(db.Model):
    __tablename__ = 'personas'

    idPersona = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    telefono = db.Column(db.String(20))
    direccion = db.Column(db.String(200))