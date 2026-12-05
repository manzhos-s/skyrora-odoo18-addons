from odoo import api, fields, models


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    mzh_allowed_product_ids = fields.Many2many(
        'product.product',
        compute='_compute_mzh_allowed_product_ids',
        string='Allowed Vendor Goods',
    )

    @api.depends('partner_id', 'partner_id.mzh_vendor_product_ids.product_id')
    def _compute_mzh_allowed_product_ids(self):
        for order in self:
            order.mzh_allowed_product_ids = order.partner_id.mzh_vendor_product_ids.mapped('product_id')

    def action_open_fill_order_wizard(self):
        self.ensure_one()
        return {
            'name': 'Fill in the Order',
            'type': 'ir.actions.act_window',
            'res_model': 'mzh.fill.order.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_order_id': self.id},
        }


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    mzh_allowed_product_ids = fields.Many2many(
        related='order_id.mzh_allowed_product_ids',
    )
    mzh_on_stock = fields.Float(
        related='product_id.qty_available',
        string='On Stock',
        readonly=True,
    )
    mzh_sold_qty = fields.Float(
        string='Sold',
        readonly=True,
        default=0.0,
    )