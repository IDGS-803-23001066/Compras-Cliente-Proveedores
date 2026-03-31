from flask import Blueprint

clientes_bp = Blueprint(
    'clientes_bp',
    __name__,
    template_folder='templates'
)

from . import routes