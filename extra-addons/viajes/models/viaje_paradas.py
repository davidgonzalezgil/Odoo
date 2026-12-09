from odoo import fields, models


class ViajeParadas(models.Model):
    _inherit = 'viajes.viaje'

    paradas_ids = fields.One2many('viajes.parada', 'viaje_id')