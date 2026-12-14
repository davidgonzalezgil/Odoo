from odoo import fields, models


class Revision(models.Model):
    _name = 'viajes.revision'
    _description = 'Revisión de vehículo'
    _rec_name = 'titulo'

    titulo = fields.Char(required=True)
    descripcion = fields.Text()
    fecha = fields.Date(default=fields.Date.context_today)
    superada = fields.Boolean(default=False)
    vehiculo_id = fields.Many2one('viajes.vehiculo', required=True,
                                 ondelete='cascade', index=True)


class VehiculoRevisiones(models.Model):
    _inherit = 'viajes.vehiculo'

    revision_ids = fields.One2many('viajes.revision', 'vehiculo_id')