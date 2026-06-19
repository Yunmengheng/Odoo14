from odoo import fields, models


class AddStudentWizard(models.TransientModel):
    _name = 'library.student.wizard'
    _description = 'Add Student Wizard'

    name = fields.Char('Name', required=True)
    student_id = fields.Char('Student ID', required=True)
    user_id = fields.Many2one('res.users', 'User')
    email = fields.Char('Email')
    phone = fields.Char('Phone')
    image = fields.Binary('Image')

    def action_create(self):
        self.ensure_one()
        self.env['library.student'].create({
            'name': self.name,
            'student_id': self.student_id,
            'user_id': self.user_id.id,
            'email': self.email,
            'phone': self.phone,
            'image': self.image,
        })

        action = self.env.ref('library.action_library_student').read()[0]
        action['target'] = 'current'
        return action
