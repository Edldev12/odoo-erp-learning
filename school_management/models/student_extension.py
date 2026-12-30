from odoo import models, fields


class SchoolStudentExtension(models.Model):
    _inherit = 'school.student'

    phone = fields.Char(string='Phone Number')