# -*- coding: utf-8 -*-
# from odoo import http


# class PythonThreading(http.Controller):
#     @http.route('/python_threading/python_threading', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/python_threading/python_threading/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('python_threading.listing', {
#             'root': '/python_threading/python_threading',
#             'objects': http.request.env['python_threading.python_threading'].search([]),
#         })

#     @http.route('/python_threading/python_threading/objects/<model("python_threading.python_threading"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('python_threading.object', {
#             'object': obj
#         })

