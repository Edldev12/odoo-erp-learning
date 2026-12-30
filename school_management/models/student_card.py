from odoo import models, fields


class StudentCard(models.Model):
    _name = 'school.student.card'
    _description = 'Student Card'

    _inherits = {
        'school.student': 'student_record_id'
    }

    student_record_id = fields.Many2one(
        'school.student',
        string='Student Record',
        required=True,
        ondelete='cascade'
    )

    card_number = fields.Char(
        string='Card Number',
        required=True
    )