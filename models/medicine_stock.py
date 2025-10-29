from odoo import models, fields

class MedicineStock(models.Model):
    _name = 'hospital.manager.stock'
    _description = 'Kho thuốc'
    _rec_name = 'medicine_id'

    medicine_id = fields.Many2one('hospital.manager.medicine', string='Thuốc', required=True)
    quantity = fields.Integer('Số lượng tồn kho')
    location = fields.Char('Vị trí kho')
    last_update = fields.Datetime('Cập nhật lần cuối', default=fields.Datetime.now) 