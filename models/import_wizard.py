from odoo import models, fields

class ImportWizard(models.TransientModel):
    _name = 'hospital.manager.import.wizard'
    _description = 'Công cụ import Excel'

    file_data = fields.Binary('File Excel', required=True)
    filename = fields.Char('Tên file')
    model_select = fields.Selection([
        ('doctor', 'Bác sĩ'),
        ('patient', 'Bệnh nhân'),
        ('medicine', 'Thuốc'),
        ('disease', 'Loại bệnh'),
    ], string='Chọn loại dữ liệu')
    update_existing = fields.Boolean('Cập nhật nếu trùng mã')
    import_log = fields.Text('Log quá trình import', readonly=True) 