from . import clientes_bp
from flask import render_template, request, redirect, url_for, flash
from models import db, Persona
import forms


# 🔍 LISTADO + BUSCADOR
@clientes_bp.route("/clientes")
def listado():

    buscar = request.args.get('buscar')

    if buscar:
        clientes = Persona.query.filter(
            Persona.nombre.like(f"%{buscar}%") |
            Persona.telefono.like(f"%{buscar}%")
        ).all()
    else:
        clientes = Persona.query.all()

    return render_template(
        "listadoClientes.html",
        clientes=clientes
    )


# ➕ AGREGAR
@clientes_bp.route("/clientes/nuevo", methods=['GET','POST'])
def agregar():

    form = forms.ClienteForm(request.form)

    if request.method == 'POST' and form.validate():

        cliente = Persona(
            nombre=form.nombre.data,
            telefono=form.telefono.data,
            direccion=form.direccion.data
        )

        db.session.add(cliente)
        db.session.commit()

        flash("Cliente registrado correctamente", "success")
        return redirect(url_for('clientes_bp.listado'))

    return render_template("agregarCliente.html", form=form)


# 📄 DETALLES + HISTORIAL (simulado por ahora)
@clientes_bp.route("/clientes/detalles")
def detalles():

    id = request.args.get('id')
    cliente = Persona.query.get(id)

    return render_template(
        "detallesClientes.html",
        cliente=cliente
    )


# ✏️ MODIFICAR
@clientes_bp.route("/clientes/modificar", methods=['GET','POST'])
def modificar():

    form = forms.ClienteForm(request.form)
    cliente = None  # 👈 importante

    if request.method == 'GET':
        id = request.args.get('id')
        cliente = Persona.query.get(id)

        form.idPersona.data = cliente.idPersona
        form.nombre.data = cliente.nombre
        form.telefono.data = cliente.telefono
        form.direccion.data = cliente.direccion

    if request.method == 'POST' and form.validate():

        cliente = Persona.query.get(form.idPersona.data)

        cliente.nombre = form.nombre.data
        cliente.telefono = form.telefono.data
        cliente.direccion = form.direccion.data

        db.session.commit()

        flash("Cliente actualizado", "success")
        return redirect(url_for('clientes_bp.listado'))

    return render_template(
        "modificarClientes.html",
        form=form,
        cliente=cliente
    )


# ❌ ELIMINAR (IMPORTANTE: no afecta ventas)
@clientes_bp.route("/clientes/eliminar", methods=['GET','POST'])
def eliminar():

    form = forms.ClienteForm(request.form)

    if request.method == 'GET':
        id = request.args.get('id')
        cliente = Persona.query.get(id)

        form.idPersona.data = cliente.idPersona
        form.nombre.data = cliente.nombre
        form.telefono.data = cliente.telefono
        form.direccion.data = cliente.direccion

    if request.method == 'POST':

        cliente = Persona.query.get(form.idPersona.data)

        db.session.delete(cliente)
        db.session.commit()

        flash("Cliente eliminado", "success")
        return redirect(url_for('clientes_bp.listado'))

    return render_template("eliminarClientes.html", form=form)