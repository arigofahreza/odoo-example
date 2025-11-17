{
    'name': "Estate",
    'version': '1.0',
    'summary': "Estate Management Module",
    'category': 'Tutorials',
    'author': "Arigo",
    'depends': ['base'],
    'data': [
        'views/estate_property_views.xml',
        'security/estate_security.xml',
        'security/ir.model.access.csv',

    ],
    'application': True,
    'installable': True,
    'license': 'AGPL-3'
}