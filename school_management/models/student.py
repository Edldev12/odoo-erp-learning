from odoo import models, fields, api
from odoo.exceptions import ValidationError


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

    # SQL constraints (Odoo 19)
    _student_id_unique = models.Constraint(
        'UNIQUE(student_id)',
        'Student ID must be unique!'
    )

    _age_positive = models.Constraint(
        'CHECK(age > 0)',
        'Student age must be greater than zero!'
    )

    # Python constraint
    @api.constrains('age')
    def _check_student_age(self):
        for record in self:
            if record.age < 18:
                raise ValidationError(
                    'Student must be at least 18 years old.'
                )

    @api.onchange('name')
    def _onchange_name(self):
        if self.name == 'Dawit Bekele':
            self.age = 22

    def practice_recordset_operations(self):
        students = self.search([])

        older_students = students.filtered(
            lambda student: student.age > 20
        )

        student_names = older_students.mapped('name')

        sorted_students = older_students.sorted(
            key=lambda student: student.age
        )

        return {
            'names': student_names,
            'sorted_names': sorted_students.mapped('name'),
        }

    def practice_final_assessment(self):
        students = self.search([])

        older_students = students.filtered(
            lambda student: student.age > 20
        )

        student_names = older_students.mapped('name')

        sorted_students = older_students.sorted(
            key=lambda student: student.age,
            reverse=True
        )

        return {
            'names': student_names,
            'sorted_names': sorted_students.mapped('name'),
        }
