from odoo import models, fields

class LibraryStudent(models.Model):
    _name = 'library.student'
    _description = 'Student'

    name = fields.Char('Name', required=True)
    student_id = fields.Char('Student ID', required=True)
    email = fields.Char('Email')
    phone = fields.Char('Phone')
    user_id = fields.Many2one('res.users', string='User')
    image = fields.Binary('Image')
