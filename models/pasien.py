from odoo import models, fields, api
from datetime import date

class KlinikPasien(models.Model):
    _name = 'klinik.pasien'
    _description = 'Data Pasien Klinik'
    
    # Warisi fitur chat dan log aktivitas (Chatter)
    _inherit = ['mail.thread', 'mail.activity.mixin']

    # --- FIELD DATABASE ---
    name = fields.Char(string='Nama Pasien', required=True)
    tanggal_lahir = fields.Date(string='Tanggal Lahir')
    usia = fields.Integer(string='Usia', compute='_compute_usia', store=True)
    
    # INI DIA FIELD GENDER YANG TADI KETINGGALAN!
    gender = fields.Selection([
        ('pria', 'Pria'),
        ('wanita', 'Wanita')
    ], string='Jenis Kelamin', default='pria')
    
    dokter_id = fields.Many2one('klinik.dokter', string='Dokter Penanggung Jawab', tracking=True)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('periksa', 'Sedang Diperiksa'),
        ('selesai', 'Selesai'),
        ('batal', 'Dibatalkan')
    ], string='Status', default='draft', tracking=True)
    
    no_hp = fields.Char(string='Nomor HP')
    alamat = fields.Text(string='Alamat')
    
    # Field Nomor Rekam Medis (Sequence)
    ref = fields.Char(string='No. Rekam Medis', required=True, copy=False, readonly=True, default='New')

    # --- FUNGSI PYTHON ---
    
    # Fungsi hitung usia otomatis
    @api.depends('tanggal_lahir')
    def _compute_usia(self):
        for record in self:
            if record.tanggal_lahir:
                today = date.today()
                usia = today.year - record.tanggal_lahir.year
                if (today.month, today.day) < (record.tanggal_lahir.month, record.tanggal_lahir.day):
                    usia -= 1
                record.usia = usia
            else:
                record.usia = 0

    # Fungsi eksekusi tombol Status Bar
    def action_periksa(self):
        for rec in self:
            rec.state = 'periksa'

    def action_selesai(self):
        for rec in self:
            rec.state = 'selesai'

    def action_batal(self):
        for rec in self:
            rec.state = 'batal'

    # Fungsi pembuat Sequence otomatis (RM-0001)
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('ref', 'New') == 'New':
                vals['ref'] = self.env['ir.sequence'].next_by_code('klinik.pasien') or 'New'
        return super(KlinikPasien, self).create(vals_list)