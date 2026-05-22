#  Phân tích lỗi:
# - Ban đầu total_students = 0.
# - Chi nhánh 1 nhập 83 -> total_students = 0 + 83 = 83. Hệ thống hiển thị 83 (ĐÚNG).
# - Sang Chi nhánh 2: Do biến ko reset, total_students vẫn = 83. 
#   Nhập thêm 60 -> total_students = 83 + 60 = 143. Hệ thống hiển thị 143 (SAI).
# - Sang Chi nhánh 3: total_students đang là 143.
#   Nhập thêm 97 -> total_students = 143 + 97 = 240. Hệ thống hiển thị 240 (SAI).
# => KẾT LUẬN: Biến tổng đặt sai vị trí nên bị cộng dồn liên tục qua các chi nhánh.


branch_count = int( input( "Nhập sô lượng chi nhánh: "))
class_count = int( input("Nhập sô lớp học của moi chi nhánh: "))

total_students = 0

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")

    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập sô học viên lớp {classroom}: "))
        total_students += student_count
    print(f"Chi nhánh {branch}: {total_students} học viên")
    total_students = 0