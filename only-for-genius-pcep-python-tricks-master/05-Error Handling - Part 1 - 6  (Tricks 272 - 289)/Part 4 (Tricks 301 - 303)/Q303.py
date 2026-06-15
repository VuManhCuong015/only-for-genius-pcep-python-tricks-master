# foo  =  (1,  2,  3)
# foo.index(0)

#them lenh print de kiem tra ket qua
foo = (1, 2, 3)

try:
    # Lấy vị trí của số 2 (số này có trong tuple)
    ket_qua = foo.index(2)
    print("Vị trí của số 2 là:", ket_qua)

    # Thử tìm số 0 (số này không có trong tuple)
    print(foo.index(0))

except ValueError as e:
    print("Đã xảy ra lỗi:", e)

    
