{
    'name': 'Gestión de panadería',
    'summary': 'Catálogo e inventario de productos de panadería',
    'description': 'Administra productos, ingredientes, precios y stock de la panadería.',
    'category': 'Inventory',
    'version': '1.0',
    'application': True,
    'depends': ['base'],
    'data': [
        'data/secuencia_pedido.xml',
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/ingredientes_views.xml',
        'views/categorias_views.xml',
        'views/pedidos_views.xml',
    ],
    'license': 'LGPL-3',
}
