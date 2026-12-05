from odoo import api, fields, models


class MzhVendorProduct(models.Model):
    _name = 'mzh.vendor.product'
    _description = 'Vendor Goods'

    partner_id = fields.Many2one('res.partner', required=True, ondelete='cascade')
    product_id = fields.Many2one('product.product', string='Product', required=True)
    default_code = fields.Char(related='product_id.default_code', string='Internal Reference', readonly=True)
    pricelist_price = fields.Float(
        string='Vendor Price',
        compute='_compute_prices',
        store=False,
    )
    last_purchase_price = fields.Float(
        string='Last Purchase Price',
        compute='_compute_prices',
        store=False,
    )

    _sql_constraints = [
        ('partner_product_uniq', 'unique(partner_id, product_id)', 'This product is already added for this vendor!')
    ]

    @api.depends('partner_id', 'product_id')
    def _compute_prices(self):
        for line in self:
            partner_id = line.partner_id._origin.id or line.partner_id.id
            if not partner_id or not line.product_id:
                line.pricelist_price = 0.0
                line.last_purchase_price = 0.0
                continue

            # 1. Price from Vendor Pricelist
            seller = line.product_id.seller_ids.filtered(lambda s: s.partner_id.id == partner_id)[:1]
            line.pricelist_price = seller.price if seller else 0.0

            # 2. Price from last confirmed Purchase Order
            last_po_line = self.env['purchase.order.line'].search([
                ('order_id.partner_id', '=', partner_id),
                ('product_id', '=', line.product_id.id),
                ('order_id.state', 'in', ['purchase', 'done']),
            ], order='date_approve desc, id desc', limit=1)
            line.last_purchase_price = last_po_line.price_unit if last_po_line else 0.0