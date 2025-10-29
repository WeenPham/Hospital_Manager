{
    'name': 'Hospital Manager',
    'version': '18.0.1.0.0',
    'summary': 'Hệ thống quản lý tổng thể bệnh viện: nhân sự, bệnh nhân, lịch khám, phòng ban, thuốc, đơn thuốc, hồ sơ khám bệnh, hóa đơn, báo cáo, import.',
    'description': '''
Hospital Manager là mô-đun quản lý tổng thể cho bệnh viện/phòng khám trên Odoo 18, hỗ trợ đầy đủ quy trình từ tiếp nhận bệnh nhân đến kê đơn, thanh toán và báo cáo thống kê.

Tính năng chính:
- Quản lý bệnh nhân: hồ sơ, lịch sử khám, thông tin liên hệ.
- Quản lý bác sĩ/nhân sự y tế: thông tin, chuyên khoa, lịch làm việc.
- Quản lý lịch hẹn: đặt lịch, trạng thái, nhắc lịch.
- Quản lý khoa/phòng ban: cấu trúc tổ chức, phân quyền theo bộ phận.
- Quản lý thuốc & tồn kho thuốc: danh mục, lô/nơi lưu, kiểm soát tồn.
- Đơn thuốc & hồ sơ khám bệnh: chẩn đoán, chỉ định, đơn thuốc, kết quả.
- Hóa đơn thanh toán: tạo hóa đơn, theo dõi trạng thái, thống kê doanh thu.
- Báo cáo thống kê: lượt khám, sử dụng thuốc, doanh thu theo thời gian.
- Công cụ import: hỗ trợ nhập nhanh dữ liệu ban đầu (bệnh nhân, thuốc...).

Đối tượng sử dụng:
- Bệnh viện đa khoa, phòng khám chuyên khoa, cơ sở y tế vừa và nhỏ.

Phân quyền điển hình:
- Quản trị hệ thống y tế (toàn quyền cấu hình, phân quyền, báo cáo tổng hợp).
- Bác sĩ/Điều dưỡng (xem/sửa hồ sơ khám, kê đơn, cập nhật điều trị).
- Lễ tân (tạo bệnh nhân mới, đặt lịch, tiếp nhận khám).
- Kế toán (xử lý hóa đơn, đối soát, báo cáo tài chính liên quan).

Phụ thuộc & yêu cầu:
- Odoo 18 (base, web).
- Thư viện Python: xlrd, xlsxwriter (phục vụ import/xuất dữ liệu từ Excel).

Dữ liệu demo:
- Cung cấp dữ liệu mẫu trong demo/demo.xml để thử nghiệm nhanh.

Hướng dẫn nhanh:
1) Cài đặt module trong Ứng dụng.
2) Vào Cấu hình để khai báo khoa/phòng, danh mục thuốc, nhân sự.
3) Tạo bệnh nhân và lịch hẹn, sau đó ghi nhận hồ sơ khám.
4) Kê đơn thuốc và xuất hóa đơn nếu cần.
5) Truy cập menu Báo cáo để xem thống kê lượt khám, thuốc, doanh thu.
''',
    'author': 'WeenPham',
    'category': 'Healthcare',
    'depends': ['base', 'web'],
    'external_dependencies': {'python': ['xlrd', 'xlsxwriter']},
    'icon': 'static/description/icon.png',
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/doctor_views.xml',
        'views/patient_views.xml',
        'views/medicine_views.xml',
        'views/disease_views.xml',
        'views/medical_record_views.xml',
        'views/prescription_views.xml',
        'views/department_views.xml',
        'views/invoice_views.xml',
        'views/medical_staff_views.xml',
        'views/appointment_views.xml',
        'views/medicine_stock_views.xml',
        'views/report_views.xml',
        'views/report_visit_stats_views.xml',
        'views/report_medicine_usage_views.xml',
        'views/report_invoice_stats_views.xml',
        'views/import_wizard_views.xml',
        'menu.xml',
    ],
    'demo': ['demo/demo.xml'],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
} 