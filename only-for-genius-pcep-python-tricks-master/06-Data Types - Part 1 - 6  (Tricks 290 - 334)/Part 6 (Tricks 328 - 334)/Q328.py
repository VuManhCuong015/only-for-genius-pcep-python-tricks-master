# x = True
# y = False
# z = False
#
# if not x or y:
#     print(1)
# elif not x or not y and z:
#     print(2)
# elif not x or y or not y and x:
#     print(3)
# else:
#     print(4)


# i = 4
# while i > 0:
#     i -= 2
#     print('*')
#     if i == 2:
#         break
# else:
#     print('*')


"""
The ABC organics company needs a simple program that
their call center will use to enter survey data for a new coffee variety.
The program must accept input and return the average rating based on a five-star scale.
The output must be rounded to two decimal places.
You need to complete the code to meet the requirements.
"""
# #code
# sum = count = done = 0
# average = 0.0
#
# while done != -1:
#     rating = float(input('Enter next rating (1-5), -1 for done'))
#     if rating == -1:
#         break
#     sum += rating
#     count += 1
#
# average = float(sum / count)
# print('The average star rating for the new coffee is: ' + format(average, '.2f'))

# x = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
#
# def func(data):
#     res = data[0][0]
#     for da in data:
#         for d in da:
#             if res < d:
#                 res = d
#     return res
#
# print(func(x[0]))

# def func(x):
#     return 1 if x % 2 != 0 else 2
#
# print(func(func(1)))

# room = input('Enter the room number: ')
# rooms = {101: 'Gathering Place', 102: 'Meeting Room'}
# if not room in rooms:
#     print('The room doesn\'t exist.')
# else:
#     print('The room name is: ' + rooms[room])



