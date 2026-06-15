#How much will the delivery cost be,
# if the order value is 1700 and the state is FL (Florida)?
order = int(input('Please enter the order value: '))
state = input('Please enter the state (as postal abbreviation): ')
delivery = 0

if state in ['NC', 'SC', 'VA']:
    if order <= 1000:
        delivery = 70
    elif 1000 < order < 2000:
        delivery = 80
    else:
        delivery = 90
else:
    delivery = 50
    if state in ['GA', 'WV', 'FL']:
        if order > 1000:
            delivery += 30
        if order < 2000 and state in ['WV', 'FL']:
            delivery += 40
        else:
            delivery += 25

print(delivery)