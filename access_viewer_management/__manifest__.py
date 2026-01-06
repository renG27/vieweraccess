{
    'name': 'Access Viewer Management',
    'version': '16.0.1.0.0',
    'summary': 'Add Read-Only (Viewer) roles for Sales, Account, Stock, Purchase, MRP',
    'description': """
        Menambahkan opsi role 'Viewer' di User Settings untuk:
        - Sales & CRM
        - Accounting
        - Inventory
        - Manufacturing
        - Purchase
        
        Viewer bisa melihat semua dokumen (All Documents) tapi Read-Only.
    """,
    'category': 'Administration',
    'author': 'DPS-2025',
    'depends': [
        'base', 
        'sale_management', 
        'account', 
        'stock', 
        'mrp', 
        'purchase', 
        'crm',
        'purchase_request' # Uncomment jika module purchase request sudah terinstall
    ],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'views/menu_visibility.xml',
    ],
    'installable': True,
    'application': False,
}