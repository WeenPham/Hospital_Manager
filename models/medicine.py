from odoo import models, fields

class Medicine(models.Model):
    _name = 'hospital.manager.medicine'
    _description = 'Thuốc'
    _rec_name = 'name'

    medicine_code = fields.Char('Mã thuốc', required=True, copy=False, index=True)
    name = fields.Char('Tên thuốc', required=True)
    category = fields.Char('Loại thuốc')
    unit = fields.Char('Đơn vị')
    price = fields.Float('Đơn giá')
    description = fields.Text('Mô tả công dụng')
    active_ingredient = fields.Char('Hoạt chất chính')
    in_stock = fields.Integer('Tồn kho hiện tại')

    _sql_constraints = [
        ('medicine_code_unique', 'unique(medicine_code)', 'Mã thuốc phải là duy nhất!'),
    ] 