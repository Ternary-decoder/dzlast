rate = int(input("Enter stars: "))
if rate == 5 or rate == 4:
     print("Nice")
elif 0 < rate < 4:
    print("Bad")
elif rate == 0:
     print('not rated film')
else:
    print('incorrect rate')