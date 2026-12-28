from odoo import models, fields


class SchoolDepartment(models.Model):
    _name = 'school.department'
    _description = 'School Department'

    name = fields.Char(
        string='Department Name',
        required=True
    )

    student_ids = fields.One2many(
        'school.student',
        'department_id',
        string='Students'
    )