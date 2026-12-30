from odoo import models, fields


class AdvancedStudent(models.Model):
    _name = 'school.student.advanced'
    _inherit = 'school.student'
    _description = 'Advanced Student'

    scholarship = fields.Boolean(
        string='Scholarship'
    )