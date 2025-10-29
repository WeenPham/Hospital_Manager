from odoo import models, fields

class MedicalStaff(models.Model):
    _name = 'hospital.manager.medical.staff'
    _description = 'Nhân viên y tế'
    _rec_name = 'name'

    staff_code = fields.Char('Mã NVYT', required=True, copy=False, index=True)
    name = fields.Char('Họ và tên', required=True)
    position = fields.Char('Chức vụ')
    phone = fields.Char('Số điện thoại')
    email = fields.Char('Email')
    department = fields.Many2one('hospital.manager.department', string='Phòng ban')
    active = fields.Boolean('Đang làm việc', default=True)

    _sql_constraints = [
        ('staff_code_unique', 'unique(staff_code)', 'Mã nhân viên phải là duy nhất!'),
    ] 