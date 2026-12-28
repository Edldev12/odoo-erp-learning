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
    'security/ir.model.access.csv',
],

    'installable': True,
    'application': True,
}