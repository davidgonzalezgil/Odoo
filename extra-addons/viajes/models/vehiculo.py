from odoo import api, fields, models


class Vehiculo(models.Model):
    _name = 'viajes.vehiculo'
    _description = 'Vehículo'
    _rec_name = 'modelo'

    modelo = fields.Char(required=True)
    marca = fields.Char()
    descripcion = fields.Text()
    propietario_id = fields.Many2one('res.users', ondelete='set null', index=True)
    viaje_ids = fields.One2many('viajes.viaje', 'vehiculo_id')

    @api.depends('modelo', 'marca')
    def _compute_display_name(self):
        for record in self:
            record.display_name = ' - '.join(filter(None, [record.modelo, record.marca]))