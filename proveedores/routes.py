from . import proveedores_bp
from flask import render_template, request, redirect, url_for
from models import db, Proveedor
import forms


# 🔹 LISTADO
@proveedores_bp.route("/proveedores")
def listado():

    estado = request.args.get("estado")  # 👈 viene del select

    if estado:
        proveedores = Proveedor.query.filter_by(estado=estado).all()
    else:
        proveedores = Proveedor.query.all()

    return render_template(
        "listado.html",
        proveedores=proveedores
    )


# 🔹 NUEVO
@proveedores_bp.route("/proveedores/nuevo", methods=['GET','POST'])
def agregar():

    create_form = forms.ProveedorCreateForm(request.form)  # ✅ CAMBIO

    if request.method == 'POST':
    
        if not create_form.validate():
            print(create_form.errors)
            return render_template("agregar.html", form=create_form)

        proveedor_existente = Proveedor.query.filter_by(
            nombre=create_form.nombre.data
        ).first()

        if proveedor_existente:
            return "El proveedor ya existe"

        prov = Proveedor(
            nombre=create_form.nombre.data,
            telefono=create_form.telefono.data,
            direccion=create_form.direccion.data,
            estado='activo'  # 🔥 regla de negocio
        )

        db.session.add(prov)
        db.session.commit()

        return redirect(url_for('proveedores.listado'))

    return render_template("agregar.html", form=create_form)

# 🔹 DETALLES
@proveedores_bp.route("/proveedores/detalles")
def detalles():

    id = request.args.get('id')
    prov = Proveedor.query.get(id)

    return render_template(
        "detalles.html",
        id=prov.idProveedor,
        nombre=prov.nombre,
        telefono=prov.telefono,
        direccion=prov.direccion
    )


# 🔹 MODIFICAR
@proveedores_bp.route("/proveedores/modificar", methods=['GET','POST'])
def modificar():

    form = forms.ProveedorUpdateForm(request.form)  # ✅ CAMBIO

    if request.method == 'GET':

        id = request.args.get('id')
        prov = Proveedor.query.get(id)

        form.idProveedor.data = prov.idProveedor
        form.nombre.data = prov.nombre
        form.telefono.data = prov.telefono
        form.direccion.data = prov.direccion
        form.estado.data = prov.estado  # ✅ IMPORTANTE


    if request.method == 'POST' and form.validate():

        prov = Proveedor.query.get(form.idProveedor.data)

        prov.nombre = form.nombre.data
        prov.telefono = form.telefono.data
        prov.direccion = form.direccion.data
        prov.estado = form.estado.data  # ✅ LIMPIO

        db.session.commit()

        return redirect(url_for('proveedores.listado'))

    return render_template(
        "modificar.html",
        form=form
    )


# 🔹 ELIMINAR (BAJA LÓGICA 🔥)
@proveedores_bp.route("/proveedores/eliminar", methods=['GET','POST'])
def eliminar():

    create_form = forms.ProveedorCreateForm(request.form)

    if request.method == 'GET':

        id = request.args.get('id')
        prov = Proveedor.query.get(id)

        create_form.nombre.data = prov.nombre
        create_form.idProveedor.data = prov.idProveedor

    if request.method == 'POST':

        id = request.form.get('idProveedor')
        prov = Proveedor.query.get(id)

        # 🔥 ELIMINACIÓN REAL
        db.session.delete(prov)
        db.session.commit()

        return redirect(url_for('proveedores.listado'))

    return render_template(
        "eliminar.html",
        form=create_form
    )