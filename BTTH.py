while True:
    so_luong = int(input("Nhập số lượng nhân viên: "))
    if so_luong > 0:
        break
    else:
        print("Số lượng nhân viên phải lớn hơn 0. Vui lòng nhập lại.")
        print("Vui lòng nhập một số nguyên hợp lệ.")
print()

for i in range(so_luong):
    ten = input("Nhập tên nhân viên: ")
    so_ngay_lam = int(input("Nhập số ngày làm: "))

    print("Dữ liệu không hợp lệ (Phải là số nguyên)\n")
    continue

if so_ngay_lam < 0 or so_ngay_lam > 22:
    print("Dữ liệu không hợp lệ\n")

if so_ngay_lam == 0:
    print("Nhân viên nghỉ toàn bộ tháng\n")

    print(f"{ten}: ", end="")
    for j in range(so_ngay_lam):
        print("*", end="")
    print()

    if so_ngay_lam >= 18:
        print("Làm việc chăm chỉ")
    elif so_ngay_lam < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")
    print()