from odoo import models, fields, api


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

    student_count = fields.Integer(
        string='Student Count',
        compute='_compute_student_count',
        store=True
    )

    @api.depends('student_ids')
    def _compute_student_count(self):
        for department in self:
            department.student_count = len(department.student_ids)