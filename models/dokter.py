from odoo import models, fields

class KlinikDokter(models.Model):
    _name = 'klinik.dokter'
    _description = 'Master Data Dokter'

    name = fields.Char(string='Nama Dokter', required=True)
    spesialisasi = fields.Char(string='Bidang Spesialis')
    no_hp = fields.Char(string='Nomor HP')