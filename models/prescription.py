from odoo import models, fields

class Prescription(models.Model):
    _name = 'hospital.manager.prescription'
    _description = 'Đơn thuốc'
    _rec_name = 'prescription_code'

    prescription_code = fields.Char('Mã đơn thuốc', required=True, copy=False, index=True)
    record_id = fields.Many2one('hospital.manager.medical.record', string='Hồ sơ khám bệnh')
    medicine_id = fields.Many2one('hospital.manager.medicine', string='Thuốc')
    quantity = fields.Integer('Số lượng')
    dosage = fields.Char('Liều dùng')
    duration = fields.Char('Thời gian dùng')
    note = fields.Text('Ghi chú thêm')

    _sql_constraints = [
        ('prescription_code_unique', 'unique(prescription_code)', 'Mã đơn thuốc phải là duy nhất!'),
    ] 