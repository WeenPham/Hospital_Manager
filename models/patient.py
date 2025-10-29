from odoo import models, fields

class Patient(models.Model):
    _name = 'hospital.manager.patient'
    _description = 'Bệnh nhân'
    _rec_name = 'name'

    patient_code = fields.Char('Mã bệnh nhân', required=True, copy=False, index=True)
    name = fields.Char('Họ tên đầy đủ', required=True)
    dob = fields.Date('Ngày sinh')
    gender = fields.Selection([
        ('male', 'Nam'),
        ('female', 'Nữ'),
        ('other', 'Khác')
    ], string='Giới tính')
    phone = fields.Char('Số điện thoại')
    address = fields.Char('Địa chỉ')
    medical_history = fields.Text('Tiền sử bệnh')
    doctor_id = fields.Many2one('hospital.manager.doctor', string='Bác sĩ điều trị')

    _sql_constraints = [
        ('patient_code_unique', 'unique(patient_code)', 'Mã bệnh nhân phải là duy nhất!'),
    ] 