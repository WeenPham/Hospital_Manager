from odoo import models, fields

class Disease(models.Model):
    _name = 'hospital.manager.disease'
    _description = 'Loại bệnh'
    _rec_name = 'name'

    name = fields.Char('Tên bệnh', required=True, copy=False, index=True)
    description = fields.Text('Mô tả')
    symptoms = fields.Text('Triệu chứng')
    treatment_guidelines = fields.Text('Hướng dẫn điều trị')

    _sql_constraints = [
        ('disease_name_unique', 'unique(name)', 'Tên bệnh phải là duy nhất!'),
    ] 