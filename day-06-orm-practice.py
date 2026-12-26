from odoo import models


class StudentORMPractice(models.Model):
    _name = 'student.orm.practice'
    _description = 'Student ORM Practice'

    def practice_create(self):
        student = self.env['school.student'].create({
            'name': 'Abebe Kebede',
            'student_id': 'ASTU006',
            'email': 'abebe@example.com',
            'age': 21,
            'department': 'Software Engineering',
        })

        return student

    def practice_search(self):
        students = self.env['school.student'].search([
            ('department', '=', 'Software Engineering')
        ])

        return students

    def practice_update(self):
        student = self.env['school.student'].search([
            ('student_id', '=', 'ASTU006')
        ], limit=1)

        if student:
            student.write({
                'age': 22
            })

        return student

    def practice_delete(self):
        student = self.env['school.student'].search([
            ('student_id', '=', 'ASTU006')
        ], limit=1)

        if student:
            student.unlink()