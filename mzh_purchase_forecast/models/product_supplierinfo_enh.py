from odoo import api, fields, models


class ProductSupplierinfo(models.Model):
    _inherit = 'product.supplierinfo'

    mzh_last_purchase_price = fields.Float(
        string='Last Purchase Price',
        compute='_compute_mzh_last_purchase_price',
        store=False,
    )

    @api.depends('partner_id', 'product_id', 'product_tmpl_id')
    def _compute_mzh_last_purchase_price(self):
        for info in self:
            partner_id = info.partner_id._origin.id or info.partner_id.id
            if not partner_id:
                info.mzh_last_purchase_price = 0.0
                continue

            domain = [
                ('order_id.partner_id', '=', partner_id),
                ('order_id.state', 'in', ['purchase', 'done']),
            ]
            if info.product_id:
                domain.append(('product_id', '=', info.product_id.id))
            elif info.product_tmpl_id:
                domain.append(('product_id.product_tmpl_id', '=', info.product_tmpl_id.id))
            else:
                info.mzh_last_purchase_price = 0.0
                continue

            last_po_line = self.env['purchase.order.line'].search(
                domain,
                order='date_approve desc, id desc',
                limit=1,
            )
            info.mzh_last_purchase_price = last_po_line.price_unit if last_po_line else 0.0