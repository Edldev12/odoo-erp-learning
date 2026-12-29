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

    def practice_recordset_operations(self):
        students = self.search([])

        # Find students older than 20
        older_students = students.filtered(
            lambda student: student.age > 20
        )

        # Get student names
        student_names = older_students.mapped('name')

        # Sort students by age
        sorted_students = older_students.sorted(
            key=lambda student: student.age
        )

        return {
            'names': student_names,
            'sorted_names': sorted_students.mapped('name'),
        }
    def practice_final_assessment(self):
        # Get all students

        students = self.search([])

        # Find students older than 20
        older_students = students.filtered(
            lambda student: student.age > 20
        )

        # Extract student names
        student_names = older_students.mapped('name')

        # Sort by age in descending order
        sorted_students = older_students.sorted(
            key=lambda student: student.age,
            reverse=True
        )

        return {
            'names': student_names,
            'sorted_names': sorted_students.mapped('name'),
        }