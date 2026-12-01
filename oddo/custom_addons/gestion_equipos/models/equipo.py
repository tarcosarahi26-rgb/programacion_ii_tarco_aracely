from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Equipo(models.Model):
    _name = 'gestion_equipos.equipo'
    _description = 'Equipo'
    _order = 'fecha_adquisicion desc'

    name = fields.Char(string='Nombre del equipo', required=True)
    tipo = fields.Selection(
        [('portatil', 'Portátil'), ('sobremesa', 'Sobremesa')],
        string='Tipo de equipo',
    )
    marca = fields.Char(string='Marca', required=True)
    modelo = fields.Char(string='Modelo', required=True)
    numero_serie = fields.Char(string='Número de serie', required=True, unique=True)
    fecha_adquisicion = fields.Date(string='Fecha de adquisición', required=True)
    estado = fields.Selection(
        [('activo', 'Activo'), ('inactivo', 'Inactivo')],
        string='Estado',
        default='activo',
    )
    usuario_asignado_id = fields.Many2one('res.users', string='Usuario asignado')
    cantidad = fields.Integer(string='Cantidad', default=1)
    costo_unitario = fields.Float(string='Costo unitario', required=True)
    costo_total = fields.Float(string='Costo total', compute='_compute_costo_total', store=True)
    

    @api.constrains('numero_serie')
    def _check_numero_serie(self):
        for record in self:
            duplicate = self.search([
                ('numero_serie', '=', record.numero_serie),
                ('id', '!=', record.id),
            ], limit=1)
            if duplicate:
                raise ValidationError(
                    "El número de serie debe ser único. Ya existe un equipo con este número."
                )

    @api.constrains('cantidad', 'costo_unitario')
    def _check_cantidad_costo(self):
        for record in self:
            if record.cantidad < 0:
                raise ValidationError("La cantidad debe ser un número positivo.")
            if record.costo_unitario < 0:
                raise ValidationError("El costo unitario no puede ser negativo.")

    @api.depends('cantidad', 'costo_unitario')
    def _compute_costo_total(self):
        for record in self:
            record.costo_total = record.cantidad * record.costo_unitario