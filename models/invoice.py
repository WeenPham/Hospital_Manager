from odoo import models, fields

class Invoice(models.Model):
    _name = 'hospital.manager.invoice'
    _description = 'Hóa đơn thanh toán'
    _rec_name = 'invoice_code'

    invoice_code = fields.Char('Mã hóa đơn', required=True, copy=False, index=True)
    patient_id = fields.Many2one('hospital.manager.patient', string='Bệnh nhân')
    medical_record_id = fields.Many2one('hospital.manager.medical.record', string='Hồ sơ khám bệnh liên quan')
    amount = fields.Float('Tổng tiền')
    payment_status = fields.Selection([
        ('unpaid', 'Chưa thanh toán'),
        ('paid', 'Đã thanh toán')
    ], string='Trạng thái thanh toán', default='unpaid')

    _sql_constraints = [
        ('invoice_code_unique', 'unique(invoice_code)', 'Mã hóa đơn phải là duy nhất!'),
    ] 