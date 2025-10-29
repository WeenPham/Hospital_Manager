from odoo import models, fields, api

class ReportInvoiceStats(models.TransientModel):
    _name = 'hospital.manager.report.invoice.stats'
    _description = 'Thống kê doanh thu theo hóa đơn'

    date_from = fields.Date('Từ ngày', required=True)
    date_to = fields.Date('Đến ngày', required=True)
    payment_status = fields.Selection([
        ('all', 'Tất cả'),
        ('paid', 'Đã thanh toán'),
        ('unpaid', 'Chưa thanh toán')
    ], string='Trạng thái thanh toán', default='all')
    doctor_id = fields.Many2one('hospital.manager.doctor', string='Bác sĩ phụ trách')
    total_amount = fields.Float('Tổng doanh thu', compute='_compute_stats')
    invoice_count = fields.Integer('Số hóa đơn', compute='_compute_stats')
    avg_invoice_value = fields.Float('Giá trị trung bình', compute='_compute_stats')

    @api.depends('date_from', 'date_to', 'payment_status', 'doctor_id')
    def _compute_stats(self):
        for rec in self:
            domain = []
            if rec.date_from:
                domain.append(('create_date', '>=', rec.date_from))
            if rec.date_to:
                domain.append(('create_date', '<=', rec.date_to))
            if rec.payment_status and rec.payment_status != 'all':
                domain.append(('payment_status', '=', rec.payment_status))
            if rec.doctor_id:
                domain.append(('medical_record_id.doctor_id', '=', rec.doctor_id.id))
            invoices = self.env['hospital.manager.invoice'].search(domain)
            rec.invoice_count = len(invoices)
            rec.total_amount = sum(inv.amount for inv in invoices)
            rec.avg_invoice_value = rec.total_amount / rec.invoice_count if rec.invoice_count else 0.0 