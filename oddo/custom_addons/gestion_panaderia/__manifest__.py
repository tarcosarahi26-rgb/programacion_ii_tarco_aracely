{
    'name': 'Gestión de panadería',
    'summary': 'Catálogo e inventario de productos de panadería',
    'description': 'Administra productos, ingredientes, precios y stock de la panadería.',
    'category': 'Inventory',
    'version': '1.0',
    'application': True,
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/ingredientes_views.xml',
    ],
    'license': 'LGPL-3',
}
