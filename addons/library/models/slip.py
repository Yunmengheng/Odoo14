from odoo import models, fields, api
from datetime import timedelta

class LibrarySlip(models.Model):
    _name = 'library.slip'
    _description = 'Loan Slip'

    book_id = fields.Many2one('library.book', string='Book', required=True)
    book_name = fields.Char(related='book_id.name', string='Book Title', readonly=True)
    book_author = fields.Char(related='book_id.author', string='Book Author', readonly=True)
    book_image = fields.Binary(related='book_id.image', string='Book Image', readonly=True)
    student_id = fields.Many2one('library.student', string='Student', required=True)
    issue_date = fields.Date('Issue Date', default=fields.Date.context_today)
    expected_return_date = fields.Date('Expected Return Date')
    actual_return_date = fields.Date('Actual Return Date')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('issued', 'Issued'),
        ('returned', 'Returned'),
        ('lost', 'Lost'),
    ], default='draft', string='Status')

    @api.onchange('issue_date')
    def _onchange_issue_date(self):
        if self.issue_date:
            self.expected_return_date = fields.Date.from_string(self.issue_date) + timedelta(days=7)

    def action_return_wizard(self):
        """Open the Return Book wizard pre-filled with this slip."""
        self.ensure_one()
        return {
            'name': 'Return Book',
            'type': 'ir.actions.act_window',
            'res_model': 'library.return.book.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_slip_id': self.id,
            }
        }

    def action_lost_wizard(self):
        """Open the Report Lost Book wizard pre-filled with this slip."""
        self.ensure_one()
        return {
            'name': 'Report Book as Lost',
            'type': 'ir.actions.act_window',
            'res_model': 'library.lost.book.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_slip_id': self.id,
            }
        }
