# from odoo import http


# class GestionPrestamo(http.Controller):
#     @http.route('/gestion_prestamo/gestion_prestamo', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/gestion_prestamo/gestion_prestamo/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('gestion_prestamo.listing', {
#             'root': '/gestion_prestamo/gestion_prestamo',
#             'objects': http.request.env['gestion_prestamo.gestion_prestamo'].search([]),
#         })

#     @http.route('/gestion_prestamo/gestion_prestamo/objects/<model("gestion_prestamo.gestion_prestamo"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('gestion_prestamo.object', {
#             'object': obj
#         })

