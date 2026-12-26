def gioi_thieu_hang_the():
    print("Chương trình thẻ thành viên quán cà phê")
    print("Hạng A: phí 200.000 đồng/năm, giảm 25% mỗi hóa đơn")
    print("Hạng B: phí 100.000 đồng/năm, giảm 10% mỗi hóa đơn")

def chon_hang_the():
    gioi_thieu_hang_the()
    while True:
        hang = input("Hạng thẻ của bạn(A/B): ").strip()
        if hang == "A" or hang == "a":
            return "A"
        if hang == "B" or hang == "b":
            return "B"
        print("Không có hạng thẻ này")

def tinh_tien_sau_giam(hang, tong_tien):
    if hang == "A":
        ty_le_giam = 0.25
    elif hang == "B":
        ty_le_giam = 0.10
    else:
        ty_le_giam = 0.0
    tien_sau_giam = tong_tien * (1 - ty_le_giam)
    return round(tien_sau_giam)

def main():
    hang_da_chon = chon_hang_the()

    while True:
        try:
            tong_tien = int(input("Nhập tổng hóa đơn(đồng): "))
            if tong_tien < 0:
                print("Tổng hóa đơn không được âm.")
                continue
            break
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ.")

    tien_phai_tra = tinh_tien_sau_giam(hang_da_chon, tong_tien)
    print(f"Hạng thẻ{hang_da_chon} - số tiền phải trả sau giảm:{tien_phai_tra} đồng")


if __name__ == "__main__":
    main()
            
        
