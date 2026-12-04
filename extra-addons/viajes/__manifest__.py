{
    'name': 'Viajes',
    'version': '20.0.1.0.0',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv', 
        'views/vehiculo.xml', 
        'views/viaje.xml',
        'views/relaciones.xml',
        'views/partner.xml',
        'views/menus.xml'
        ],
    'demo': ['demo/vehiculos.xml'],
    'installable': True,
    'application': True
}