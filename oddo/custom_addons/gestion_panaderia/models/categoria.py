from odoo import fields, models


class Categoria(models.Model):
    _name = 'gestion_panaderia.categoria'
    _description = 'Categoría de producto'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    descripcion = fields.Text(string='Descripción')
    active = fields.Boolean(string='Activa', default=True)
    producto_ids = fields.One2many('gestion_panaderia.producto', 'categoria_id', string='Productos')