from odoo import models, fields, api
from odoo.exceptions import ValidationError
import re

class Doctor(models.Model):
    _name = 'hospital.manager.doctor'
    _description = 'Bác sĩ'
    _rec_name = 'name'

    doctor_code = fields.Char('Mã bác sĩ', required=True, copy=False, index=True)
    name = fields.Char('Họ và tên đầy đủ', required=True)
    specialty = fields.Char('Chuyên khoa', required=True)
    phone = fields.Char('Số điện thoại')
    email = fields.Char('Email')
    department = fields.Many2one('hospital.manager.department', string='Phòng ban')
    active = fields.Boolean('Đang làm việc', default=True)
    total_patients = fields.Integer('Tổng số bệnh nhân đã khám', compute='_compute_total_patients')
    user_id = fields.Many2one('res.users', string='Người dùng liên kết')

    _sql_constraints = [
        ('doctor_code_unique', 'unique(doctor_code)', 'Mã bác sĩ phải là duy nhất!'),
    ]

    def _compute_total_patients(self):
        for rec in self:
            rec.total_patients = self.env['hospital.manager.patient'].search_count([('doctor_id', '=', rec.id)])

    @api.constrains('phone')
    def _check_phone(self):
        for rec in self:
            if rec.phone and not re.match(r'^0\d{9}$', rec.phone):
                raise ValidationError('Số điện thoại phải đúng định dạng Việt Nam (0xxxxxxxxx)') 