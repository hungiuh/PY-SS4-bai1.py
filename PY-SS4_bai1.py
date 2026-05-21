money = int(input('Nhập tiền hoa đo ban đầu: '))
print("Hoá đơn thanh toán")
if money >= 500000:
    print("số tiền giảm giá", money*0.1)
    print("số tiền thanh toán", money * 0.9)
elif money < 500000 and money > 0:
    print("số tiền giảm giá","0" )
    print("số tiền thanh toán", money)