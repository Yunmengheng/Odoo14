from odoo import models, fields, api
from odoo.exceptions import UserError


FINE_AMOUNT = 50.0  # Fine amount in USD for losing a book


class LostBookWizard(models.TransientModel):
    _name = 'library.lost.book.wizard'
    _description = 'Report Lost Book Wizard'

    slip_id = fields.Many2one('library.slip', string='Loan Slip', required=True, readonly=True)
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        default=lambda self: self.env.company.currency_id,
        readonly=True,
    )
    book_id = fields.Many2one(related='slip_id.book_id', string='Book', readonly=True)
    book_price = fields.Float(related='slip_id.book_id.price', string='Book Price', readonly=True)
    fine_amount = fields.Float(
        string='Fine Amount',
        default=FINE_AMOUNT,
        readonly=True,
    )
    total_payable = fields.Float(
        string='Total Payable',
        compute='_compute_total_payable',
        readonly=True,
    )

    @api.depends('book_price', 'fine_amount')
    def _compute_total_payable(self):
        for rec in self:
            rec.total_payable = rec.book_price + rec.fine_amount

    def action_confirm_lost(self):
        self.ensure_one()
        slip = self.slip_id.sudo()
        if slip.state != 'issued':
            raise UserError("This book is not currently checked out.")

        # Mark the book and the slip as lost
        slip.book_id.sudo().state = 'lost'
        slip.sudo().write({
            'state': 'lost',
            'actual_return_date': fields.Date.context_today(self),
        })

        return {'type': 'ir.actions.client', 'tag': 'reload'}
