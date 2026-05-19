# Bảng thiết kế dữ liệu
# | Tên biến            | Câu hỏi input                                 | Kiểu dữ liệu  | Điều kiện validation
# |---------------------|-----------------------------------------------|---------------|
# | employee_id         | Nhập ID nhân sự                               | str           | Không để trống
# | full_name           | Nhập họ và tên                                | str           | Không để trống
# | salary              | Nhập lương theo mệnh giá VND (lương > 0)      | float         | Lớn hơn 0
# | score_kpi           | Nhập điểm hiệu suất (từ 1.0 đến 5.0)          | float         | Trong khoảng từ 1.0 đến 5.0
# | year_of_experience  | Nhập số năm kinh nghiệm (số năm >= 0)         | int           | Lớn hơn 0
# | add_choice          | Bạn có muốn nhập thêm một nhân sự khác không  | str           | Chỉ nhận y và n

add_choice = 'y'

while add_choice == 'y':

    print('==============================================')
    print('   KIOSK HR: CẬP NHẬT HỒ SƠ VÀ ĐÁNH GIÁ KPI')
    print('==============================================\n')
    print('[Nhập thông tin nhân viên]')

    employee_id = ''

    while employee_id.strip() == '':

        employee_id = input('1. Nhập ID nhân sự: ')

        if employee_id.strip() == '':
            print('ID nhân sự không được để trống')

    full_name = ''

    while full_name.strip() == '':

        full_name = input('2. Nhập họ và tên: ')

        if full_name.strip() == '':
            print('Họ và tên không được để trống')

    salary = 0

    while salary <= 0:

        salary = float(input('3. Nhập lương theo mệnh giá VND (lương > 0): '))

        if salary <= 0:
            print('Lương không thể bé hơn hoặc bằng 0')

    score_kpi = 0

    while score_kpi < 1 or score_kpi > 5:

        score_kpi = float(input('4. Nhập điểm hiệu suất (từ 1.0 đến 5.0): '))

        if score_kpi < 1 or score_kpi > 5:
            print('Điểm KPI phải nằm trong khoảng 1.0 đến 5.0')

    year_of_experience = 0

    while year_of_experience <= 0:

        year_of_experience = int(input('5. Nhập số năm kinh nghiệm (số năm >= 0): '))

        if year_of_experience <= 0:
            print('Số năm kinh nghiệm không thể bé hơn hoặc bằng 0')

    while not(add_choice == 'y' or add_choice == 'n'):
        add_choice = input('Bạn có muốn nhập thêm một nhân sự khác không (y/n): ')

        if not(add_choice == 'y' or add_choice == 'n'):
            print('Vui lòng nhập lựa chọn y/n')

print('Đang tắt Kiosk ... Tạm biệt')