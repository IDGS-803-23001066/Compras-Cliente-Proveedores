from . import insumos_bp
from flask import render_template, request, redirect, url_for
from models import db, Insumo
import forms


# 🔹 LISTADO
@insumos_bp.route("/insumos")
def listado():

    insumos = Insumo.query.filter_by(estado='activo').all()

    return render_template(
        "listadoInsumos.html",
        insumos=insumos
    )


# 🔹 NUEVO
@insumos_bp.route("/insumos/nuevo", methods=['GET','POST'])
def agregar():

    form = forms.InsumoForm()

    if request.method == 'POST':
        if not form.validate():
            return render_template("insumos/agregar.html", form=form)

        existe = Insumo.query.filter_by(nombre=form.nombre.data).first()
        if existe:
            return "El insumo ya existe"

        insumo = Insumo(
            nombre=form.nombre.data,
            unidadCompra=form.unidadCompra.data,
            unidadMinima=form.unidadMinima.data,
            merma=form.merma.data or 0,
            stock=form.stock.data
        )

        db.session.add(insumo)
        db.session.commit()

        return redirect(url_for('insumos.listado'))

    return render_template("agregarInsumos.html", form=form)


# 🔹 MODIFICAR
@insumos_bp.route("/insumos/modificar", methods=['GET','POST'])
def modificar():

    form = forms.InsumoForm(request.form)

    if request.method == 'GET':
        id = request.args.get('id')
        insumo = Insumo.query.get(id)

        form.idInsumo.data = insumo.idInsumo
        form.nombre.data = insumo.nombre
        form.unidadCompra.data = insumo.unidadCompra
        form.unidadMinima.data = insumo.unidadMinima
        form.merma.data = insumo.merma
        form.stock.data = insumo.stock

    if request.method == 'POST' and form.validate():

        insumo = Insumo.query.get(form.idInsumo.data)

        insumo.nombre = form.nombre.data
        insumo.unidadCompra = form.unidadCompra.data
        insumo.unidadMinima = form.unidadMinima.data
        insumo.merma = form.merma.data
        insumo.stock = form.stock.data

        db.session.commit()

        return redirect(url_for('insumos.listado'))

    return render_template("modificarInsumos.html", form=form)


# 🔹 ELIMINAR (BAJA LÓGICA)
@insumos_bp.route("/insumos/eliminar", methods=['GET','POST'])
def eliminar():

    form = forms.InsumoForm(request.form)

    if request.method == 'GET':
        id = request.args.get('id')
        insumo = Insumo.query.get(id)

        form.idInsumo.data = insumo.idInsumo
        form.nombre.data = insumo.nombre

    if request.method == 'POST':
        insumo = Insumo.query.get(form.idInsumo.data)
        insumo.estado = 'inactivo'

        db.session.commit()

        return redirect(url_for('insumos.listado'))

    return render_template("eliminarInsumos.html", form=form)