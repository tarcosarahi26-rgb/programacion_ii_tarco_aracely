
Categoria = env['gestion_panaderia.categoria']
Producto = env['gestion_panaderia.producto']


for c in Categoria.search([]): print(c.id, '|', c.name)


un_id = Producto.search([('name', '=', 'Croissant')], limit=1).id
producto = Producto.browse(un_id)
print(producto.id, producto.name, producto.precio, producto.stock)

for p in Producto.search([('categoria_id.name', '=', 'Pan'), ('precio', '>', 1)]):
    print(p.name, '|', p.precio)


print('ANTES:', producto.name, producto.precio, producto.stock)
producto.write({'precio': 1.40, 'stock': 15})
print('DESPUÉS:', producto.name, producto.precio, producto.stock)


pocos = Producto.search([('stock', '<', 5)])
print('ANTES:', [(p.name, p.stock) for p in pocos])
pocos.write({'stock': 10})
print('DESPUÉS:', [(p.name, p.stock) for p in pocos])


borrar = Producto.search([('name', '=', 'Jugo de naranja')], limit=1)
print('Existe antes:', borrar.exists(), borrar.name)
borrar.unlink()
print('Existe después:', borrar.exists())

cat_pan = Categoria.search([('name', '=', 'Pan'), ('descripcion', '=', 'DEMO')], limit=1)
for p in Producto.search([('categoria_id', '=', cat_pan.id)]): print(p.name, '->', p.categoria_id.name)


print(cat_pan.name, cat_pan.producto_ids)
for p in cat_pan.producto_ids: print(' -', p.name, p.precio)


dominio = ['&', ('categoria_id.name', '=', 'Pan'), '|', ('precio', '>', 1.45), '!', ('stock', '>', 12)]
for p in Producto.search(dominio): print(p.name, '|', p.precio, '|', p.stock)


for p in Producto.search([], order='precio desc', limit=3): print(p.name, p.precio)


print('PÁGINA 1:', Producto.search([], order='precio desc', limit=3, offset=0).mapped('name'))
print('PÁGINA 2:', Producto.search([], order='precio desc', limit=3, offset=3).mapped('name'))
print('PÁGINA 3:', Producto.search([], order='precio desc', limit=3, offset=6).mapped('name'))


for p in Producto.search([('categoria_id.name', '=', 'Galletas')]): print(p.name, '|', p.categoria_id.name, '|', p.categoria_id.descripcion)


print('Total de productos:', Producto.search_count([]))
print('Productos de Pan:', Producto.search_count([('categoria_id.name', '=', 'Pan')]))


for cat, total in Producto._read_group([], groupby=['categoria_id'], aggregates=['id:count']): print(cat.name, '->', total)

print('Stock total:', Producto._read_group([], aggregates=['stock:sum'])[0][0])


print('Precio promedio:', round(Producto._read_group([], aggregates=['precio:avg'])[0][0], 2))


minimo, maximo = Producto._read_group([], aggregates=['precio:min', 'precio:max'])[0]
print('Precio mínimo:', minimo, '| Precio máximo:', maximo)

resumen = Producto._read_group([], groupby=['categoria_id'], aggregates=['id:count', 'stock:sum', 'precio:avg'])
for cat, cant, stock, prom in resumen: print(cat.name, '| productos:', cant, '| stock:', stock, '| precio promedio:', round(prom, 2))


env.cr.commit()