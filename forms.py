from flask_wtf import FlaskForm
from wtforms import Form, HiddenField, IntegerField, StringField, FloatField, SelectField
from wtforms import validators


# 🔷 PROVEEDORES
class ProveedorCreateForm(Form):
    idProveedor = HiddenField()

    nombre = StringField('Nombre', [
        validators.DataRequired()
    ])

    telefono = StringField('Teléfono', [
        validators.DataRequired(),
        validators.Regexp(r'^[0-9]+$')
    ])

    direccion = StringField('Dirección', [
        validators.DataRequired()
    ])

class ProveedorUpdateForm(Form):

    idProveedor = HiddenField()

    nombre = StringField('Nombre', [
        validators.DataRequired()
    ])

    telefono = StringField('Teléfono', [
        validators.DataRequired()
    ])

    direccion = StringField('Dirección', [
        validators.DataRequired()
    ])

    estado = SelectField('Estado', choices=[
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo')
    ])


# 🔷 COMPRAS
class CompraForm(Form):

    idProveedor = SelectField('Proveedor', coerce=int)


# 🔷 CLIENTES
class ClienteForm(Form):

    nombre = StringField('Nombre', [
        validators.DataRequired()
    ])

    telefono = StringField('Teléfono', [
        validators.DataRequired(),
        validators.Regexp(r'^[0-9]+$')
    ])

class InsumoForm(Form):

    idInsumo = HiddenField()

    nombre = StringField('Nombre', [
        validators.DataRequired()
    ])

    unidadCompra = StringField('Unidad de Compra', [
        validators.DataRequired()
    ])

    unidadMinima = StringField('Unidad Mínima', [
        validators.DataRequired()
    ])

    merma = FloatField('Merma (%)')

    stock = FloatField('Stock Inicial', [
        validators.DataRequired()
    ])


class ClienteForm(Form):

    idPersona = IntegerField('ID')

    nombre = StringField('Nombre', [
        validators.DataRequired(),
        validators.Length(min=2, max=100)
    ])

    telefono = StringField('Teléfono', [
        validators.DataRequired(),
        validators.Length(min=10, max=20)
    ])

    direccion = StringField('Dirección', [
        validators.Optional(),
        validators.Length(max=200)
    ])