# x = 0
# assert x == 0 #OK

# x = 1
# assert x == 0 #AssertionError

# assert <điều kiện>: Kiểm tra tính đúng đắn của dữ liệu.
# - Nếu điều kiện ĐÚNG (True): Chương trình chạy tiếp bình thường.
# - Nếu điều kiện SAI (False): Chương trình dừng ngay lập tức và báo lỗi AssertionError.
# => Dùng để bắt lỗi logic sớm trong quá trình phát triển (debug).
# Trong Python, khi sử dụng assert, cú pháp của nó là:
# assert <điều kiện>, <thông báo lỗi>

def tinh_trung_binh(danh_sach):
    # Dùng assert để kiểm tra: danh sách không được rỗng
    assert len(danh_sach) > 0, "Danh sách không được để trống!"
    return sum(danh_sach) / len(danh_sach)

# 1. Trường hợp dữ liệu đúng:
du_lieu = [10, 20, 30]
ket_qua = tinh_trung_binh(du_lieu)
print(f"Kết quả: {ket_qua}") 

# 2. Trường hợp dữ liệu sai (danh sách rỗng):
# Lệnh assert sẽ gây ra AssertionError và dừng chương trình tại đây.
# danh_sach_rong = []
# print("Đang chuẩn bị tính...")
# tinh_trung_binh(danh_sach_rong)
# print("Dòng này sẽ không bao giờ được in ra.")