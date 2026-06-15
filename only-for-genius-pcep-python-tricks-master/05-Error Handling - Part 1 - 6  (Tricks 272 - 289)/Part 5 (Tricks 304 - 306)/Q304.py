#
# try:
#     raise Exception
# except:
#     print("c")
# except BaseException:
#    print("a")
# except Exception:
#    print("b")
#

#fix
try:
    raise Exception
except Exception:
    print("b")
except BaseException:
    print("a")
except:
    print("c")

#code lỗi vì sắp xếp vị trí của exceptions chưa hợp lý
# BaseException là lớp cha cao nhất.

# Exception là lớp con của BaseException.
# BaseException (Cha của tất cả):
# Bạn rất ít khi cần bắt lỗi này vì nó bao gồm cả những tín hiệu hệ thống
# như yêu cầu tắt chương trình.

# Exception
# (Cha của các lỗi logic): Hầu hết các lỗi bạn gặp trong lập trình
# (như chia cho 0, sai kiểu dữ liệu) đều nằm dưới lớp này.

# ArithmeticError (Lỗi toán học):
# Lớp cha của các lỗi tính toán.

# ZeroDivisionError (Lỗi chia cho 0): Lỗi cụ thể.

# LookupError (Lỗi tìm kiếm):

# IndexError (Sai chỉ số danh sách).

# KeyError (Sai khóa trong dictionary).

# ValueError (Lỗi giá trị):
# Truyền giá trị không hợp lệ vào hàm.