from odoo import models, fields, api
from odoo.exceptions import UserError


class ReturnBookWizard(models.TransientModel):
    _name = 'library.return.book.wizard'
    _description = 'Return Book Wizard'

    slip_id = fields.Many2one('library.slip', string='Loan Slip', required=True, readonly=True)
    book_id = fields.Many2one(related='slip_id.book_id', string='Book', readonly=True)
    student_id = fields.Many2one(related='slip_id.student_id', string='Student', readonly=True)

    rating = fields.Selection([
        ('5', '⭐⭐⭐⭐⭐  Excellent'),
        ('4', '⭐⭐⭐⭐  Good'),
        ('3', '⭐⭐⭐  Average'),
        ('2', '⭐⭐  Poor'),
        ('1', '⭐  Terrible'),
    ], string='Rating', required=True)
    review_text = fields.Text('Your Review')

    def action_return(self):
        self.ensure_one()
        slip = self.slip_id.sudo()
        if slip.state != 'issued':
            raise UserError("This book has already been returned or marked as lost.")

        # Mark the book as returned
        slip.book_id.sudo().state = 'returned'
        slip.sudo().write({
            'state': 'returned',
            'actual_return_date': fields.Date.context_today(self),
        })

        # Save the review
        if self.rating or self.review_text:
            self.env['library.review'].sudo().create({
                'book_id': slip.book_id.id,
                'student_id': slip.student_id.id,
                'rating': self.rating,
                'comment': self.review_text,
            })

        # Close the wizard and reload the view
        return {'type': 'ir.actions.client', 'tag': 'reload'}
