Klinik Medika - Odoo 19 Custom Module

Sebuah modul *custom* tingkat Enterprise untuk Odoo versi 19 yang dirancang khusus untuk mendigitalisasi dan mengotomatisasi sistem pendaftaran, rekam medis, dan manajemen pasien di klinik kesehatan.

Fitur Utama (Enterprise Level)
Modul ini dibangun dengan mengimplementasikan standar fitur profesional Odoo:
* **Relational Database (`Many2one`):** Sistem terintegrasi yang menghubungkan secara dinamis antara Master Data Pasien dengan Master Data Dokter.
* **Automated Workflow (Status Bar):** Implementasi *Pipeline/Kanban state* (Draft -> Sedang Diperiksa -> Selesai) yang dikendalikan melalui sistem *Action Button*.
* **Smart Sequence (Auto-Numbering):** *Generator* Nomor Rekam Medis (RM-0001, dst) otomatis pada *backend* setiap kali data pasien baru dibuat.
* **Audit Trail & Internal Communication (Chatter):** Pemanfaatan *Inheritance* modul `mail` untuk mengaktifkan pelacakan rekam jejak (*log history*) secara *real-time* atas setiap perubahan data.
* **Computed Fields:** Otomatisasi perhitungan matematika di *backend* (penghitung usia instan berbasis tanggal lahir) menggunakan *decorator* `@api.depends`.

Arsitektur Sistem
* **Framework:** Odoo 19
* **Bahasa Pemrograman:** Python 3, XML, PostgreSQL
* **Pola Arsitektur:** MVC (Model-View-Controller) bawaan Odoo ORM.

---
*Dibuat dan dipublikasikan oleh Mohamad Ilman sebagai dokumentasi portofolio Odoo Developer.*
