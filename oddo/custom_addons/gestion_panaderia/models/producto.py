from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Producto(models.Model):
    _name = 'gestion_panaderia.producto'
    _description = 'Producto de panadería'
    _order = 'name'

    name = fields.Char(string='Nombre del producto', required=True)
    precio = fields.Monetary(
        string='Precio',
        currency_field='currency_id',
        required=True,
        default=0.0,
    )
    currency_id = fields.Many2one(
        'res.currency',
        string='Moneda',
        required=True,
        default=lambda self: self.env.company.currency_id,
    )
    stock = fields.Integer(string='Stock', required=True, default=0)
    categoria_id = fields.Many2one(
        'gestion_panaderia.categoria',
        string='Categoría',
    )

    @api.constrains('precio', 'stock')
    def _check_precio_stock(self):
        for producto in self:
            if producto.precio < 0:
                raise ValidationError('El precio no puede ser negativo.')
            if producto.stock < 0:
                raise ValidationError('El stock no puede ser negativo.')
