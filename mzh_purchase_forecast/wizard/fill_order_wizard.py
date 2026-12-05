from datetime import timedelta
from odoo import fields, models
from odoo.exceptions import UserError


class FillOrderWizard(models.TransientModel):
    _name = 'mzh.fill.order.wizard'
    _description = 'Fill Purchase Order from Forecast'

    order_id = fields.Many2one('purchase.order', required=True)
    days = fields.Integer(string='Days to Use', default=30, required=True)
    coefficient = fields.Float(string='Stock Coefficient', default=1.0, required=True)

    def action_fill_order(self):
        self.ensure_one()
        if self.days <= 0:
            raise UserError("Days must be greater than zero.")
        if self.coefficient <= 0:
            raise UserError("Stock coefficient must be greater than zero.")

        products = self.order_id.partner_id.mzh_vendor_product_ids.mapped('product_id')
        if not products:
            raise UserError("This vendor has no goods assigned.")

        date_from = fields.Datetime.now() - timedelta(days=self.days)
        sales_data = self.env['sale.order.line']._read_group(
            domain=[
                ('product_id', 'in', products.ids),
                ('order_id.state', 'in', ['sale', 'done']),
                ('order_id.date_order', '>=', date_from),
            ],
            groupby=['product_id'],
            aggregates=['product_uom_qty:sum'],
        )
        sales_map = {product.id: qty for product, qty in sales_data}

        lines_to_create = []
        for product in products:
            sold_qty = sales_map.get(product.id, 0.0)
            needed_qty = (sold_qty * self.coefficient) - product.qty_available
            if needed_qty > 0:
                lines_to_create.append({
                    'order_id': self.order_id.id,
                    'product_id': product.id,
                    'product_qty': round(needed_qty, 2),
                    'mzh_sold_qty': sold_qty,
                })

        if not lines_to_create:
            raise UserError("No products need restocking based on this calculation.")

        self.order_id.order_line.unlink()
        self.env['purchase.order.line'].create(lines_to_create)
        return {'type': 'ir.actions.act_window_close'}