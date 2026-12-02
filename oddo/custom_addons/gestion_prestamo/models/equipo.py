from odoo import fields, models


class EquipoPrestamo(models.Model):
    _name = 'equipo.prestamos.equipo'
    _description = 'Equipo para préstamos'

    name = fields.Char(string='Nombre del equipo', required=True)
    codigo = fields.Char(string='Código', required=True)
    categoria = fields.Char(string='Categoría', required=True)
    estado = fields.Selection(
        [
            ('disponible', 'Disponible'),
            ('prestado', 'Prestado'),
            ('mantenimiento', 'Mantenimiento'),
        ],
        string='Estado',
        default='disponible',
        required=True,
    )