# -*- coding: utf-8 -*-

Equipo = env['equipo.prestamos.equipo']

EQUIPOS = [
    {'codigo': 'EQ-0101', 'name': 'Laptop Dell Latitude 5440', 'categoria': 'laptop'},
    {'codigo': 'EQ-0102', 'name': 'Laptop HP ProBook 450', 'categoria': 'laptop'},
    {'codigo': 'EQ-0103', 'name': 'Proyector Epson EB-X51', 'categoria': 'proyector'},
    {'codigo': 'EQ-0105', 'name': 'Camara Canon EOS', 'categoria': 'camara'},
    {'codigo': 'EQ-0104', 'name': 'Tripode Manfrotto', 'categoria': 'otro'},
]

creados = 0

for equipo in EQUIPOS:
    codigo = equipo['codigo']
    if Equipo.search_count([('codigo', '=', codigo)]):
        print(f"{codigo} ya existe, se omite")
        continue

    Equipo.create(equipo)
    creados += 1
    print(f"{codigo}: creado")

env.cr.commit()

total = Equipo.search_count([])
print(f"\n{creados} equipos nuevos. Total en la base de datos: {total}")
