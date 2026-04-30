from odoo import models, fields

class ResCompany(models.Model):
    _inherit = 'res.company'

    inpe_barcode = fields.Binary(string="INPE Barcode Image")
    inpe_barcode_on_invoice = fields.Boolean(string="Show on Invoices", default=True)
    inpe_barcode_on_quotation = fields.Boolean(string="Show on Quotations", default=False)
