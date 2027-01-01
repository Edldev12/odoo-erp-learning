{
    'name': 'School Management',
    'version': '19.0.1.0.0',
    'summary': 'Manage students and school departments',
    'description': """
        A simple school management module.
        Manage students and their departments.
    """,
    'category': 'Education',
    'author': 'Edlawit Tsegaye',
    'license': 'LGPL-3',

    'depends': [
        'base',
    ],

    'data': [
    'security/security.xml',
    'security/ir.model.access.csv',
    'views/res_users_views.xml',
    'views/student_views.xml',
    'views/department_views.xml',
    'views/menu_views.xml',
],

    'installable': True,
    'application': True,
}