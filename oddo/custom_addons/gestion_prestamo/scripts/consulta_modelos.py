# Instancia de modelo
Etiqueta = env['equipo.prestamos.etiqueta']
# recuperar datos de la base de datos
etiquetas = Etiqueta.search([])
# imprimir ids
etiquetas

etiquetas.ids

# ver lista de un campo especifico
etiquetas.mapped('name')

#tamaño de un arreglo
len(arreglo)
len(etiquetas)

#filtrar datos de base de datos
equipos.filtered(lambda e: e.estado == 'disponible')

#ordenar
equipos.sorted('name', reverse=True)
# o
equipos.sorted(key=lambda e: (e.categoria, e.name))
#borrae cache de shell
env.cr.rollback()
env.invalidate_all()#luego volver a  montar los modelos y consultar en base de datos

a = Equipo.browse([1, 2, 3])
b = Equipo.browse([2, 3, 4])

# Unión (todos los registros de a y b sin duplicados)
a | b

# Intersección (solo los registros que están en ambos)
a & b
# recorrer un recordset

for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo'+prestamo.equipo_id.name)

Equipo=env['equipo.prestamos.equipos']
equipos=Equipo.search([])
for equipo in equipos:
    print("Nombre del equipo: "+equipo.name)
    if (equipo.marca_id):
        print("marca: "+equipo.marca_id.name)
#saber el nombre de no se que
 env.user.name
'OdooBot'

Equipo = env["equipo.prestamos.equipos"]
equipos = Equipo.search([])
for equipo in equipos:
  print("Nombre del equipo: " + equipo.name)
  if equipo.marca_id:
    print("marca: " + equipo.marca_id.name)


# Contexto usuario
env.user.name

# Consulta de grupos de Usuarios
env.ref("base.group_user")

# Consulta de contexto
env.context
{"lang": "en_US", "tz": "Europe/Brussels", "uid": 1}

# sudo - privilegios elevados
env['equipo.prestamos.prestamo'].sudo().search_count([])

#consultas
Equipo.search([('estado','=','disponible')])

Equipo.search([('estado','=','disponible'),('name','=','Laptop')])


nombre equipo : MONITOR 24"


Equipo.search_count([])

Equipo.search_count([("estado", "=", "disponible")])
# Dominios de rango
Equipo.search([("estado", "=", "disponible")])
Equipo.search([("estado", "!=", "disponible")])
Equipo.search([("estado", "in", ["disponible", "mantenimiento"])])





>>> for equipos in Equipo.search([], order='name desc', limit=2, offset=0):
...     print(" nombre equipo: ", equipo.name)
... 
 nombre equipo:  monitor lg 32 pulgadas
 nombre equipo:  monitor lg 32 pulgadas



>>> print(" cantidad equipos", contar_equipos)
 cantidad equipos 8
>>> cantidad_equipos_disponibles=Equipo.search_count([('estado','=','disponible')])
>>> print(" cantidad de equipos disponibles :", cantidad_equipos_disponibles)
 cantidad de equipos disponibles : 6
>>> cantidad_equipos_mantenimiento=Equipo.search_count([('estado','=','mantenimiento')])
>>> print(" cantidad de equipos en mantenimiento:", cantidad_equipos_mantenimiento)
 cantidad de equipos en mantenimiento: 1
>>> equipos=Equipo.search([('estado','!=','disponible')])
>>> equipos
equipo.prestamos.equipo(2, 1)
>>> Equipo.search([("estado", "in", ["disponible", "mantenimiento"])])
equipo.prestamos.equipo(2, 3, 4, 5, 6, 8, 7)
>>> equipos=Equipo.search([("estado", "in", ["disponible", "mantenimiento"])])
>>> equipos
equipo.prestamos.equipo(2, 3, 4, 5, 6, 8, 7)
>>> equipos=Equipo.search_count([("estado", "in", ["disponible", "mantenimiento"])])
>>> equipos
7
>>> equipos=Equipo.search_count([('name', 'like','moni')])
>>> equipos
1
>>> equipos=Equipo.search_count([('name', 'like','MONI')])
>>> equipos
0
>>> equipos=Equipo.search_count([('name', 'ilike','MONI')])
>>> equipos
1
>>> Equipo.search([("estado", "in", ["disponible", "mantenimiento"])])
equipo.prestamos.equipo(2, 3, 4, 5, 6, 8, 7)
>>> equpos=Equipo.search_count([("estado", "not in", ["disponible", "mantenimiento"])])
>>> equipos
1
>>> equipos=Equipo.search_count([('name', 'ilike','MONI')])
>>> equipos=Equipo.search_count([('name', 'not ilike','MONI')])
>>> equipos
7
>>> equipos=Equipo.search_count([('id','>=',3)])
>>> equipos
6
>>> equipos=Equipo.search_count([('id','<=',3)])
>>> equipos
3
>>> equipos=Equipo.search_count([('id','<',3)])
>>> equipos
2
>>> equipos=Equipo.search_count([('id','>',3)])
>>> equipos
5
>>> equipos=Equipo.search_count([('id','!=',3)])
>>> equipos
7



equipos=Equipo.search(['|',('estado','=','disponible'),('categoria','=','impresora')])
>>> equipos
equipo.prestamos.equipo(3, 4, 5, 6, 8, 7)
>>> equipos=Equipo.search(['|',('estado','=','disponible'),('categoria','=','proyector')])
>>> equipos
equipo.prestamos.equipo(3, 4, 5, 6, 8, 7)
>>> equipos=Equipo.search([('estado','=','disponible'),'|',('estado','=','disponible'),('categoria','=','proyector')])
>>> equipos
equipo.prestamos.equipo(3, 4, 5, 6, 8, 7)
equipos=Equipo.search(['|',('estado','=','disponible'),('categoria','=','impresora')])
>>> equipos
equipo.prestamos.equipo(3, 4, 5, 6, 8, 7)
>>> equipos=Equipo.search(['|',('estado','=','disponible'),('categoria','=','proyector')])
>>> equipos
equipo.prestamos.equipo(3, 4, 5, 6, 8, 7)
>>> equipos=Equipo.search([('estado','=','disponible'),'|',('estado','=','disponible'),('categoria','=','proyector')])
>>> equipos
equipo.prestamos.equipo(3, 4, 5, 6, 8, 7)
>>> 
equipos=Equipo.search(['|',('estado','=','disponible'),('categoria','=','impresora')])
>>> equipos
equipo.prestamos.equipo(3, 4, 5, 6, 8, 7)
>>> equipos=Equipo.search(['|',('estado','=','disponible'),('categoria','=','proyector')])
>>> equipos
equipo.prestamos.equipo(3, 4, 5, 6, 8, 7)
>>> equipos=Equipo.search([('estado','=','disponible'),'|',('estado','=','disponible'),('categoria','=','proyector')])
>>> equipos
equipo.prestamos.equipo(3, 4, 5, 6, 8, 7)
>>> 

def dominio_equipos(categoria=None, solo_disponibles=False):
    filtro=[]
    if categoria:
        filtro.append(('categoria', '=', 'categoria'))
        if solo_disponibles:
            filtro.append(('estado', '=', 'disponible'))
    return self.env['equipo.prestamos.equipo'].search(filtro)







def dominio_equipos(categoria=None, solo_disponibles=False):
    filtro=[]
    if categoria:
        filtro.append(('categoria', '=', categoria))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return env['equipo.prestamos.equipo'].search(filtro)




Etiqueta=env['equipo.prestamos.etiqueta']
Etiqueta.create([{'name':'Equipo de oficina', 'codigo': 'eq011', 'descripcion': 'descripcion equipos de oficina'}, {'name': 'Mesas de oficina', 'codigo': ... # cortado en la imagen
env.cr.commit()


equipo=Equipo.browse(1)
>>> equipo.write({'name':'laptop ABC'})
True
>>> env.cr.commit()


Equipo.search([('categoria','=','otro')]).write({'estado': 'mantenimiento'})
True
>>> env.cr.commit()


Etiqueta.create([{'name':'Equipo de oficina', 'codigo': 'eq011', 'descripcion': 'descripcion equipos de oficina'}])

Etiqueta.create([
    'name':'Monitor SAMNCUM 55 PULGADAS', 
    'codigo': 'mon021', 
    'categoria': 'otro',
    'prestamo_ids': [
        Command.create({'solicitante_id':1, 'fecha_prestamo': '2026-12-01'}),
        Command.create({'solicitante_id':2, 'fecha_prestamo': '2026-12-12'}),
    ]

])

 Equipo.search_read([('estado','=','disponible')], ['name','codigo','categoria'])



 env['equipo.prestamos.prestamo']read.group(
        domain=[],
        groupby=['estado'],
        aggregate={'id': 'count'},
 )]

env['equipo.prestamos.prestamo']._read_group(
    domain=[('estado', '!=', 'devuelto')],
    groupby=['solicitante_id', 'fecha_prestamo:month'],
    aggregates=['id:count'],
)
contador = env['equipo.prestamos.prestamo']._read_group(
    domain=[('estado', '!=', 'devuelto')],
    groupby=['solicitante_id', 'fecha_prestamo:month'],
    aggregates=['id:count'],
)

Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:sum'])
Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:avg'])
Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:min','dias_atraso:max'])