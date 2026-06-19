from odoo import fields, models


class AddBookWizard(models.TransientModel):
    _name = 'library.book.wizard'
    _description = 'Add Book Wizard'

    name = fields.Char('Title', required=True)
    author = fields.Char('Author')
    isbn = fields.Char('ISBN')
    price = fields.Float('Price')
    image = fields.Binary('Image')

    def action_create(self):
        self.ensure_one()
        self.env['library.book'].create({
            'name': self.name,
            'author': self.author,
            'isbn': self.isbn,
            'price': self.price,
            'image': self.image,
        })

        action_xmlid = 'library.action_library_book_available'
        if self.env.user.has_group('library.group_librarian'):
            action_xmlid = 'library.action_library_book'

        action = self.env.ref(action_xmlid).read()[0]
        action['target'] = 'current'
        return action
