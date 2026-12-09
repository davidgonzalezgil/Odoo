from urllib.parse import urlencode
from markupsafe import Markup
from odoo import api, fields, models


class Parada(models.Model):
    _name = 'viajes.parada'
    _description = 'Parada de viaje'
    _rec_name = 'titulo'

    titulo = fields.Char(required=True)
    descripcion = fields.Text()
    fecha = fields.Date(default=fields.Date.context_today)
    duracion = fields.Float(help='Duración en horas')
    localizacion = fields.Char()
    viaje_id = fields.Many2one('viajes.viaje', required=True, ondelete='cascade')
    completada = fields.Boolean(default=False)
    mapa_embed = fields.Html(compute='_compute_mapa_embed', sanitize=False)

    def marcar_completada(self):
        for record in self:
            record.completada = not record.completada

    @api.depends('localizacion')
    def _compute_mapa_embed(self):
        for record in self:
            if not record.localizacion:
                record.mapa_embed = '<p>Ubicación no disponible</p>'
                continue
            query = urlencode({'q': record.localizacion, 'output': 'embed'})
            url = 'https://www.google.com/maps?' + query
            record.mapa_embed = Markup(
                '<iframe title="Mapa de la parada" width="100%%" height="300" '
                'loading="lazy" referrerpolicy="no-referrer" src="%s"></iframe>'
            ) % url