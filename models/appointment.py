from odoo import models, fields

class Appointment(models.Model):
    _name = 'hospital.manager.appointment'
    _description = 'Lịch khám'
    _rec_name = 'appointment_code'

    appointment_code = fields.Char('Mã lịch khám', required=True, copy=False, index=True)
    patient_id = fields.Many2one('hospital.manager.patient', string='Bệnh nhân')
    doctor_id = fields.Many2one('hospital.manager.doctor', string='Bác sĩ')
    date = fields.Date('Ngày khám')
    time = fields.Char('Giờ khám')
    status = fields.Selection([
        ('scheduled', 'Đã lên lịch'),
        ('done', 'Đã khám'),
        ('cancelled', 'Đã hủy')
    ], string='Trạng thái', default='scheduled')
    notes = fields.Text('Ghi chú')

    _sql_constraints = [
        ('appointment_code_unique', 'unique(appointment_code)', 'Mã lịch khám phải là duy nhất!'),
    ] 