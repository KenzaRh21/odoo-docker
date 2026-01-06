{
    'name': 'Gestion des incidents',
    'version': '1.0',
    'summary': 'Module de gestion des incidents simples',
    'description': 'Ce module permet de gérer des incidents simples.',
    'author': 'RAIHAN Kenza',
    'category': 'Tools',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/incident_view.xml',
    ],
    'installable': True,
    'application': True,
}
