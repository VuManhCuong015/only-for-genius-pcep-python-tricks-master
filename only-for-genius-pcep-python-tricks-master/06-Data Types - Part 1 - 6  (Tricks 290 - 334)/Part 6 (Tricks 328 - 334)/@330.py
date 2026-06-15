data = [[42, 17, 23, 13], [11, 9, 3, 7]]
res = data[0][0]

for da in data:
    for d in da:
        if res > d:
            res = d

print(res)