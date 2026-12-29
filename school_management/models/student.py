from odoo import models, fields, api


class Student(models.Model):
    _name = 'school.student'
    _description = 'Student Information'

    name = fields.Char(
        string='Student Name',
        required=True
    )

    student_id = fields.Char(
        string='Student ID',
        required=True,
        index=True,
        copy=False
    )

    department_id = fields.Many2one(
        'school.department',
        string='Department'
    )

    email = fields.Char(string='Email')
    age = fields.Integer(string='Age')

    active = fields.Boolean(
        string='Active',
        default=True
    )

    _sql_constraints = [
        (
            'student_id_unique',
            'UNIQUE(student_id)',
            'Student ID must be unique!'
        )
    ]

    @api.onchange('name')
    def _onchange_name(self):
        if self.name == 'Dawit Bekele':
            self.age = 22