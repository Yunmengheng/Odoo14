from odoo import models, fields, api

class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Book'

    name = fields.Char('Title', required=True)
    author = fields.Char('Author')
    isbn = fields.Char('ISBN')
    description = fields.Text('Description')
    image = fields.Binary('Image')
    price = fields.Float('Price')
    state = fields.Selection([
        ('available', 'Available'),
        ('borrowed', 'Checked Out'),
        ('returned', 'Returned'),
        ('lost', 'Lost'),
    ], default='available', string='Status')

    def action_check_out(self):
        from odoo.exceptions import UserError
        for book in self:
            if book.state == 'available':
                student = self.env['library.student'].search([('user_id', '=', self.env.uid)], limit=1)
                if not student:
                    raise UserError("Only registered students can check out books. No student profile was found for your user.")
                # Use sudo() to modify the book status and create the slip record
                book.sudo().state = 'borrowed'
                self.env['library.slip'].sudo().create({
                    'book_id': book.id,
                    'student_id': student.id,
                    'issue_date': fields.Date.context_today(self),
                    'state': 'issued',
                })

    def action_view_slip(self):
        self.ensure_one()
        # Find the active slip for this book
        slip = self.env['library.slip'].sudo().search([
            ('book_id', '=', self.id),
            ('state', '=', 'issued')
        ], limit=1)
        if not slip:
            slip = self.env['library.slip'].sudo().search([
                ('book_id', '=', self.id)
            ], order='id desc', limit=1)
        if not slip:
            from odoo.exceptions import UserError
            raise UserError("No loan slips found for this book.")
            
        # Resolve the student read-only form view XML id
        view = self.env.ref('library.view_library_slip_form_student', raise_if_not_found=False)
        return {
            'name': 'Loan Slip',
            'type': 'ir.actions.act_window',
            'res_model': 'library.slip',
            'res_id': slip.id,
            'view_mode': 'form',
            'views': [(view.id if view else False, 'form')],
            'target': 'new',  # Render as a read-only modal popup
        }
