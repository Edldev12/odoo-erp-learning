from odoo import models, fields


class Student(models.Model):
    _name = 'school.student'
    _description = 'Student Information'

    name = fields.Char(string='Student Name', required=True)

    student_id = fields.Char(
        string='Student ID',
        required=True,
        index=True,
        copy=False
    )

    email = fields.Char(string='Email')
    age = fields.Integer(string='Age')
    department = fields.Char(string='Department')
    active = fields.Boolean(string='Active', default=True)

    _sql_constraints = [
        ('student_id_unique', 'UNIQUE(student_id)',
         'Student ID must be unique!')
    ]