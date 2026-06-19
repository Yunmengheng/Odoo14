from odoo import api, fields, models


class ReportTotalCostSummary(models.AbstractModel):
    _name = 'report.library.report_total_cost_summary'
    _description = 'Student Total Cost Summary Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        student = self.env['library.student'].search([('user_id', '=', self.env.uid)], limit=1)
        slips = self.env['library.slip']

        if student:
            slips = self.env['library.slip'].search([
                ('student_id', '=', student.id),
                ('state', '=', 'lost'),
            ], order='actual_return_date desc, id desc')

        total_sum = sum(slips.mapped('book_id.price'))

        return {
            'doc_ids': slips.ids,
            'doc_model': 'library.slip',
            'docs': slips,
            'student': student,
            'total_sum': total_sum,
            'currency': self.env.company.currency_id,
            'report_date': fields.Date.context_today(self).strftime('%B %d, %Y'),
        }
