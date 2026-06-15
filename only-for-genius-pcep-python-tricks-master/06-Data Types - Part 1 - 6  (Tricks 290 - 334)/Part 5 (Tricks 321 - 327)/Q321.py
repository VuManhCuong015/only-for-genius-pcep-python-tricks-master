"""
Để hiểu đoạn mã print(chr(ord('p') + 3)), chúng ta hãy phân tích từng bước theo thứ tự ưu tiên
(từ trong ra ngoài):ord('p'): Hàm ord() trả về mã Unicode (ASCII) của ký tự đó.
Trong bảng mã, ký tự 'p' có giá trị là 112.+ 3: Chúng ta cộng thêm 3 vào giá trị này:
$112 + 3 = 115$.chr(115): Hàm chr() làm ngược lại với ord(); nó nhận vào một con số và trả về ký tự tương ứng với mã đó.
112 là 'p'113 là 'q'114 là 'r'115 là 's'Vì vậy, kết quả cuối cùng in ra màn hình là ký tự 's'.
"""



"""
Đáp án đúng là dlroW olleH.

Giải thích:
Dòng code print(str[::-1]) sử dụng một kỹ thuật cực kỳ phổ biến trong Python gọi là Slicing (cắt chuỗi). Cấu trúc của nó là [start : stop : step]:

start (để trống): Bắt đầu từ cuối chuỗi (vì step là số âm).

stop (để trống): Kết thúc ở đầu chuỗi.

step là -1: Đây là phần quan trọng nhất. Nó ra lệnh cho Python duyệt chuỗi ngược từ phải sang trái với bước nhảy là 1.

Khi duyệt ngược như vậy, chuỗi 'Hello World' sẽ được đảo ngược hoàn toàn thành 'dlroW olleH'.

Tóm tắt:

[::-1] là mẹo (idiom) nhanh nhất và gọn nhất để đảo ngược một chuỗi trong Python.

Nếu step là 1 (mặc định), nó sẽ in ra nguyên văn 'Hello World'.

Vì step là -1, mọi ký tự được lấy theo thứ tự lùi dần từ cuối lên đầu.
"""

# print(type(+1E10))
# print(type(5.0))
# print(type('True'))
# print(type(False))



# print(not 0)
# print(not 23)
# print(not '')
# print(not 'Peter')
# print(not None)

# data = 'abbabadaadbbaccabc'
# print(data.count('ab', 1))
# print(chr(ord('z') - 2))
# print('Peter' 'Wellert')
# print(float('1.3'))

# x = 1
# if x > 0 or x < 1:
#     print("1")
# if x > 1:
#     print("2")
# elif x >= 1:
#     print("3")
# else:
#     print("4")


# def func(text, num):
#     while num > 0:
#         print(text)
#         num = num - 1
#
# func('Hello', 3)