from odoo import models, fields, api

class ReportMedicineUsage(models.TransientModel):
    _name = 'hospital.manager.report.medicine.usage'
    _description = 'Thống kê sử dụng thuốc'

    date_from = fields.Date('Từ ngày', required=True)
    date_to = fields.Date('Đến ngày', required=True)
    medicine_id = fields.Many2one('hospital.manager.medicine', string='Thuốc')
    category = fields.Char('Loại thuốc')
    total_quantity_used = fields.Integer('Tổng số lượng đã kê', compute='_compute_total_quantity')
    top_medicines = fields.Text('Top thuốc được dùng nhiều nhất')

    @api.depends('date_from', 'date_to', 'medicine_id', 'category')
    def _compute_total_quantity(self):
        for rec in self:
            domain = []
            if rec.medicine_id:
                domain.append(('medicine_id', '=', rec.medicine_id.id))
            if rec.category:
                domain.append(('medicine_id.category', '=', rec.category))
            if rec.date_from:
                domain.append(('record_id.diagnosis_date', '>=', rec.date_from))
            if rec.date_to:
                domain.append(('record_id.diagnosis_date', '<=', rec.date_to))
            prescriptions = self.env['hospital.manager.prescription'].search(domain)
            rec.total_quantity_used = sum(p.quantity for p in prescriptions) 