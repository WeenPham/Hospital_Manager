from odoo import models, fields

class Department(models.Model):
    _name = 'hospital.manager.department'
    _description = 'Phòng ban'
    _rec_name = 'name'

    name = fields.Char('Tên phòng ban', required=True, copy=False, index=True)
    head_doctor_id = fields.Many2one('hospital.manager.doctor', string='Trưởng khoa')
    description = fields.Text('Mô tả')
    location = fields.Char('Khu vực trong bệnh viện')

    _sql_constraints = [
        ('department_name_unique', 'unique(name)', 'Tên phòng ban phải là duy nhất!'),
    ] 