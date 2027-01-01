from odoo import models, fields


class ResUsers(models.Model):
    _inherit = 'res.users'

    school_department_id = fields.Many2one(
        'school.department',
        string='School Department'
    )