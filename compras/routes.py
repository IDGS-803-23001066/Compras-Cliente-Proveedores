
from flask import render_template, request, redirect, url_for
from datetime import datetime
from models import ProveedorInsumo
from flask import jsonify
from sqlalchemy import text

# 🔷 Blueprint
from . import compras_bp

# 🔷 Modelos
from models import db, Compra, DetalleCompra, Proveedor, Insumo


# 🔹 LISTADO DE COMPRAS (básico por ahora)
@compras_bp.route("/compras")
def listado():

    compras = Compra.query.all()

    return render_template(
        "listadoCompras.html",
        compras=compras
    )

from sqlalchemy import text

@compras_bp.route("/compras/nueva", methods=['GET','POST'])
def nueva_compra():

    proveedores = Proveedor.query.filter_by(estado='activo').all()
    insumos = Insumo.query.all()

    if request.method == 'POST':
        try:
            proveedor_id = request.form.get('proveedor')

            if not proveedor_id:
                return "Debes seleccionar un proveedor"

            # 🔥 CREAR COMPRA
            compra = Compra(
                idProveedor=proveedor_id,
                fecha=datetime.now()
            )

            db.session.add(compra)
            db.session.flush()  # obtener ID

            insumos_ids = request.form.getlist('insumo[]')
            cantidades = request.form.getlist('cantidad[]')
            precios = request.form.getlist('precio[]')

            if not insumos_ids:
                raise Exception("Debes agregar al menos un insumo")

            # 🔥 EVITAR DUPLICADOS
            usados = set()

            for i in range(len(insumos_ids)):

                if not insumos_ids[i]:
                    continue

                if insumos_ids[i] in usados:
                    raise Exception("Insumo duplicado en la compra")

                usados.add(insumos_ids[i])

                cantidad = float(cantidades[i])
                precio = float(precios[i])

                # 🔥 LLAMAR PROCEDIMIENTO
                db.session.execute(
                    text("CALL registrar_compra_detalle(:compra, :insumo, :cantidad, :precio)"),
                    {
                        "compra": compra.idCompra,
                        "insumo": insumos_ids[i],
                        "cantidad": cantidad,
                        "precio": precio
                    }
                )

            db.session.commit()

            return redirect(url_for('compras.listado'))

        except Exception as e:
            db.session.rollback()
            return f"Error en compra: {e}"

    return render_template(
        "nueva.html",
        proveedores=proveedores,
        insumos=insumos
    )

@compras_bp.route("/compras/precio")
def obtener_precio():

    proveedor_id = request.args.get('proveedor')
    insumo_id = request.args.get('insumo')

    relacion = ProveedorInsumo.query.filter_by(
        idProveedor=proveedor_id,
        idInsumo=insumo_id
    ).first()

    if relacion:
        return jsonify({"precio": relacion.precioReferencia})
    
    return jsonify({"precio": 0})


@compras_bp.route("/compras/insumos_proveedor")
def insumos_proveedor():

    proveedor_id = int(request.args.get('proveedor'))

    relaciones = ProveedorInsumo.query.filter_by(
        idProveedor=proveedor_id
    ).all()

    data = []
    vistos = set()  # 🔥 evitar repetidos

    for r in relaciones:

        if r.idInsumo in vistos:
            continue

        vistos.add(r.idInsumo)

        data.append({
            "id": r.insumo.idInsumo,
            "nombre": r.insumo.nombre
        })

    return jsonify(data)


@compras_bp.route("/proveedor_insumo", methods=["GET", "POST"])
def proveedor_insumo():

    proveedores = Proveedor.query.all()
    insumos = Insumo.query.all()

    if request.method == "POST":

        proveedor = request.form.get("proveedor")

        # 🔥 AHORA SON LISTAS
        insumos_ids = request.form.getlist("insumo[]")
        precios = request.form.getlist("precio[]")

        errores = []
        agregados = 0

        for insumo, precio in zip(insumos_ids, precios):

            # 🔥 IGNORAR FILAS VACÍAS
            if not insumo or not precio:
                continue

            # 🔥 VALIDAR DUPLICADO
            existe = ProveedorInsumo.query.filter_by(
                idProveedor=proveedor,
                idInsumo=insumo
            ).first()

            if existe:
                errores.append(f"Insumo ID {insumo} ya existe")
                continue

            nuevo = ProveedorInsumo(
                idProveedor=proveedor,
                idInsumo=insumo,
                precioReferencia=precio
            )

            db.session.add(nuevo)
            agregados += 1

        db.session.commit()

        # 🔥 MENSAJES BONITOS (usa flash si quieres pro UX)
        if errores:
            print("Errores:", errores)

        print(f"{agregados} insumos agregados")

        return redirect(url_for("compras.proveedor_insumo"))

    return render_template(
        "proveedor_insumo.html",
        proveedores=proveedores,
        insumos=insumos
    )

@compras_bp.route("/compras/detalle/<int:id>")
def detalle_compra(id):

    compra = Compra.query.get_or_404(id)

    data = []

    for d in compra.detalles:
        data.append({
            "insumo": d.insumo.nombre,
            "cantidad": d.cantidad,
            "precio": d.precio,
            "subtotal": d.cantidad * d.precio
        })

    return jsonify(data)
