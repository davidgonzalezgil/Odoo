from odoo import fields, models


class Partner(models.Model):
    _inherit = 'res.partner'

    conductor = fields.Boolean(default=False)
    viaje_ids = fields.Many2many(
        'viajes.viaje', 'viajes_pasajero_rel', 'partner_id', 'viaje_id',
        string='Viajes como pasajero', readonly=True,
    )
    viajes_conducidos_ids = fields.One2many(
        'viajes.viaje', 'conductor_id', string='Viajes como conductor', readonly=True,
    )