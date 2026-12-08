from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Pedido(models.Model):
    _name = 'gestion_panaderia.pedido'
    _description = 'Pedido de panadería'
    _order = 'fecha_pedido desc, name'

    name = fields.Char(
        string='Referencia',
        required=True,
        copy=False,
        default=lambda self: (
            self.env['ir.sequence'].next_by_code('gestion_panaderia.pedido') or 'Nuevo'
        ),
    )
    cliente = fields.Char(string='Cliente', required=True)
    fecha_pedido = fields.Date(
        string='Fecha del pedido',
        required=True,
        default=fields.Date.context_today,
    )
    producto_id = fields.Many2one(
        'gestion_panaderia.producto',
        string='Producto',
        required=True,
    )
    cantidad = fields.Integer(string='Cantidad', required=True, default=1)
    precio_unitario = fields.Monetary(
        string='Precio unitario',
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
    total = fields.Monetary(
        string='Total',
        currency_field='currency_id',
        compute='_compute_total',
        store=True,
    )
    estado = fields.Selection(
        [
            ('borrador', 'Borrador'),
            ('confirmado', 'Confirmado'),
            ('entregado', 'Entregado'),
            ('cancelado', 'Cancelado'),
        ],
        string='Estado',
        required=True,
        default='borrador',
    )
    notas = fields.Text(string='Notas')

    @api.depends('cantidad', 'precio_unitario')
    def _compute_total(self):
        for pedido in self:
            pedido.total = pedido.cantidad * pedido.precio_unitario

    @api.onchange('producto_id')
    def _onchange_producto_id(self):
        if self.producto_id:
            self.precio_unitario = self.producto_id.precio
            self.currency_id = self.producto_id.currency_id

    @api.constrains('cantidad', 'precio_unitario')
    def _check_cantidad_precio(self):
        for pedido in self:
            if pedido.cantidad <= 0:
                raise ValidationError('La cantidad debe ser mayor que cero.')
            if pedido.precio_unitario < 0:
                raise ValidationError('El precio unitario no puede ser negativo.')
