from odoo import api, fields, models


class Vehiculo(models.Model):
    _name = 'viajes.vehiculo'
    _description = 'Vehículo'
    _rec_name = 'modelo'

    modelo = fields.Char(required=True)
    marca = fields.Char()
    descripcion = fields.Text()