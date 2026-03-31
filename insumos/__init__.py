from flask import Blueprint

insumos_bp = Blueprint(
    'insumos',
    __name__,
    template_folder='templates'
)

from . import routes