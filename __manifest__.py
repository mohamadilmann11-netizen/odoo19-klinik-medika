{
    'name': 'Klinik Medika',
    'version': '1.0',
    'category': 'Healthcare',
    'summary': 'Sistem Informasi Klinik Medika',
    'description': """
        Modul custom Odoo 19 untuk manajemen Klinik Medika.
    """,
    'author': 'Mohamad Ilman',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',  # <--- Tambahkan di sini
        'views/pasien_views.xml',
        'views/dokter_views.xml', # <--- Tambahkan baris ini
    ],
    'application': True,
    'installable': True,
}