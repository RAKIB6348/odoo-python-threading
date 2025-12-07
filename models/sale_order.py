from odoo import fields, models, api
import time



class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_thread(self):
        time.sleep(15)
        # The print function works only after the sleep function ends.
        print('finish')