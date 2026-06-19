from odoo import models, fields

class LibraryReview(models.Model):
    _name = 'library.review'
    _description = 'Review'

    book_id = fields.Many2one('library.book', string='Book', required=True)
    student_id = fields.Many2one('library.student', string='Student', required=True)
    rating = fields.Selection([
        ('1', '1 Star'),
        ('2', '2 Stars'),
        ('3', '3 Stars'),
        ('4', '4 Stars'),
        ('5', '5 Stars'),
    ], string='Rating')
    comment = fields.Text('Comment')
