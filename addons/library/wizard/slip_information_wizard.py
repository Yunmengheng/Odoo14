from odoo import models, fields, api

class SlipInformationWizard(models.TransientModel):
    _name = 'library.slip.wizard'
    _description = 'Slip Information Wizard'
    slip_id = fields.Many2one('library.slip', 'Slip')
