from odoo import models, fields

class MedicalRecord(models.Model):
    _name = 'hospital.manager.medical.record'
    _description = 'Hồ sơ khám bệnh'
    _rec_name = 'record_code'

    record_code = fields.Char('Mã hồ sơ', required=True, copy=False, index=True)
    patient_id = fields.Many2one('hospital.manager.patient', string='Bệnh nhân')
    doctor_id = fields.Many2one('hospital.manager.doctor', string='Bác sĩ phụ trách')
    disease_id = fields.Many2one('hospital.manager.disease', string='Bệnh chẩn đoán')
    diagnosis_date = fields.Date('Ngày khám', required=True)
    symptoms = fields.Text('Triệu chứng ghi nhận')
    notes = fields.Text('Ghi chú thêm')
    prescription_ids = fields.One2many('hospital.manager.prescription', 'record_id', string='Đơn thuốc liên quan')

    _sql_constraints = [
        ('record_code_unique', 'unique(record_code)', 'Mã hồ sơ phải là duy nhất!'),
    ] 