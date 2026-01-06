from odoo import models, fields, api

class Incident(models.Model):
    _name = 'gestion.incident'
    _description = 'Incident'

    name = fields.Char(string='Titre', required=True)
    description = fields.Text(string='Description')
    date_creation = fields.Datetime(string='Date de création', default=fields.Datetime.now)
    etat = fields.Selection([
        ('nouveau', 'Nouveau'),
        ('en_cours', 'En cours'),
        ('resolu', 'Résolu')
    ], string='État', default='nouveau')
