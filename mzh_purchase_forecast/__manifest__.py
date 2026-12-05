{
    'name': 'Purchase Forecast',
    'version': '18.0.1.0.0',
    'category': 'Purchase',
    'summary': 'Filter vendor products and auto-fill purchase orders based on sales forecast',
    'author': 'Oleksandr Manzhos',
    'depends': ['purchase', 'stock', 'sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'views/res_partner_enh_views.xml',
        'views/purchase_order_enh_views.xml',
        'views/product_supplierinfo_enh_views.xml',
        'wizard/fill_order_wizard_views.xml',
    ],
    'installable': True,
    'license': 'LGPL-3',
}