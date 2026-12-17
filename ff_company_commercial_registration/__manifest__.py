{
    "name": "Flous Flow Commercial Registration",
    "version": "20.0.1.0.17",
    "summary": "Show the Saudi commercial registration number on invoices and POS receipts",
    "author": "Flous Flow",
    'website': 'https://flousflow.com',
    "license": "LGPL-3",
    "depends": ["l10n_sa", "account", "point_of_sale", "ff_pos_fast_entry"],
    "data": [
        "views/res_company_views.xml",
        "report/invoice.xml",
        "receipt/pos_receipt.xml",
    ],
    "installable": True,
    "application": False,
}
