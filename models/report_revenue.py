from odoo import models

class ReportRevenue(models.TransientModel):
    _name = 'hospital.manager.report.revenue'
    _description = 'Báo cáo doanh thu theo hóa đơn' 