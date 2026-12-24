def gioi_thieu_the():
    """Giới thiệu phí thường niên và tỷ lệ giảm giá của hai hạng thẻ.

    Args:
        Không có.

    Returns:
        None: In ra màn hình thông tin Hạng A (200.000 đồng/năm, giảm 25%)
            và Hạng B (100.000 đồng/năm, giảm 10%).
    """
    print("Hạng A: phí 200.000 đồng/năm, giảm 25% mỗi hóa đơn")
    print("Hạng B: phí 100.000 đồng/năm, giảm 10% mỗi hóa đơn")


def chon_hang_the():
    """Hỏi và nhận hạng thẻ thành viên mà khách muốn chọn.

    Args:
        Không có.

    Returns:
        str: Hạng thẻ hợp lệ ("A" hoặc "B").
    """
    while True:
        hang = input("Chọn hạng thẻ (A/B): ").strip().upper()
        if hang in ("A", "B"):
            return hang
        print("Hạng thẻ không hợp lệ. Vui lòng chọn A hoặc B.")


def lay_ty_le_giam(hang_the):
    """Xác định tỷ lệ giảm giá tương ứng với hạng thẻ thành viên.

    Args:
        hang_the (str): Hạng thẻ ("A" -> 0.25 tương ứng 25%;
            "B" -> 0.10 tương ứng 10%).

    Returns:
        float: Tỷ lệ giảm giá (0.25 hoặc 0.10; trả về 0.0 nếu không khớp).
    """
    if hang_the == "A":
        return 0.25
    if hang_the == "B":
        return 0.10
    return 0.0


def tinh_tien_sau_giam(tien_goc, hang_the):
    """Tính số tiền hóa đơn phải trả sau khi áp dụng giảm giá theo hạng thẻ.

    Args:
        tien_goc (float): Tổng tiền hóa đơn trước giảm giá (đơn vị: đồng).
        hang_the (str): Hạng thẻ thành viên ("A" giảm 25%, "B" giảm 10%).

    Returns:
        float: Số tiền phải trả sau giảm giá (đơn vị: đồng).
    """
    ty_le = lay_ty_le_giam(hang_the)
    return tien_goc * (1 - ty_le)


def main():
    """Điều phối luồng chạy chính của chương trình thẻ thành viên.

    Args:
        Không có.

    Returns:
        None: Chạy giới thiệu, nhận lựa chọn và in hóa đơn sau giảm.
    """
    gioi_thieu_the()
    hang_the = chon_hang_the()
    tien_goc = float(input("Nhập tiền hóa đơn gốc (đồng): "))
    tien_phai_tra = tinh_tien_sau_giam(tien_goc, hang_the)
    print(f"Tiền phải trả sau giảm giá: {tien_phai_tra:,.0f} đồng")