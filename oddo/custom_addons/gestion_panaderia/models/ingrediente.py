from odoo import fields, models


class Ingrediente(models.Model):
    _name = 'gestion.panaderia.ingrediente'
    _description = 'Ingrediente de panadería'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código')
    cantidad = fields.Float(string='Cantidad', default=0.0)
    num_ingredientes = fields.Integer(string='Número de ingredientes', default=0)
    descripcion = fields.Text(string='Descripción')
