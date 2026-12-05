from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    mzh_vendor_product_ids = fields.One2many(
        'mzh.vendor.product',
        'partner_id',
        string='Goods',
    )