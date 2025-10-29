from odoo import models, fields, api

class ReportVisitStats(models.TransientModel):
    _name = 'hospital.manager.report.visit.stats'
    _description = 'Thống kê lượt khám bệnh'

    date_from = fields.Date('Từ ngày', required=True)
    date_to = fields.Date('Đến ngày', required=True)
    doctor_id = fields.Many2one('hospital.manager.doctor', string='Bác sĩ')
    department_id = fields.Many2one('hospital.manager.department', string='Phòng ban')
    total_visits = fields.Integer('Tổng lượt khám', compute='_compute_total_visits')
    results = fields.Text('Kết quả thống kê')

    @api.depends('date_from', 'date_to', 'doctor_id', 'department_id')
    def _compute_total_visits(self):
        for rec in self:
            domain = [('diagnosis_date', '>=', rec.date_from), ('diagnosis_date', '<=', rec.date_to)]
            if rec.doctor_id:
                domain.append(('doctor_id', '=', rec.doctor_id.id))
            if rec.department_id:
                domain.append(('doctor_id.department', '=', rec.department_id.id))
            rec.total_visits = self.env['hospital.manager.medical.record'].search_count(domain) 