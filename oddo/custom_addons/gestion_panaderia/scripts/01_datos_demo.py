
Categoria = env['gestion_panaderia.categoria']
Producto = env['gestion_panaderia.producto']

Producto.search([('categoria_id.descripcion', '=', 'DEMO')]).unlink()
Categoria.search([('descripcion', '=', 'DEMO')]).unlink()

pan = Categoria.create({'name': 'Pan', 'descripcion': 'DEMO'})
pasteles = Categoria.create({'name': 'Pasteles', 'descripcion': 'DEMO'})
galletas = Categoria.create({'name': 'Galletas', 'descripcion': 'DEMO'})
bebidas = Categoria.create({'name': 'Bebidas', 'descripcion': 'DEMO'})
postres = Categoria.create({'name': 'Postres', 'descripcion': 'DEMO'})
print((pan + pasteles + galletas + bebidas + postres).mapped('name'))

productos = Producto.create([
    {'name': 'Pan integral', 'categoria_id': pan.id, 'precio': 1.50, 'stock': 30},
    {'name': 'Pan de yuca', 'categoria_id': pan.id, 'precio': 0.60, 'stock': 4},
    {'name': 'Croissant', 'categoria_id': pan.id, 'precio': 1.25, 'stock': 3},
    {'name': 'Torta de chocolate', 'categoria_id': pasteles.id, 'precio': 18.00, 'stock': 5},
    {'name': 'Torta de tres leches', 'categoria_id': pasteles.id, 'precio': 16.00, 'stock': 2},
    {'name': 'Galleta de avena', 'categoria_id': galletas.id, 'precio': 0.50, 'stock': 40},
    {'name': 'Galleta de chispas', 'categoria_id': galletas.id, 'precio': 0.75, 'stock': 25},
    {'name': 'Café pasado', 'categoria_id': bebidas.id, 'precio': 1.00, 'stock': 50},
    {'name': 'Jugo de naranja', 'categoria_id': bebidas.id, 'precio': 1.75, 'stock': 12},
    {'name': 'Flan', 'categoria_id': postres.id, 'precio': 2.00, 'stock': 8},
])
env.cr.commit()
for p in productos: print(p.name, '|', p.categoria_id.name, '|', p.precio, '|', p.stock)
