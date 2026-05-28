Unit_price = float(input("Nhập vào đơn giá của một sản phẩm: "))
Quantity = float(input("Nhập vào số lượng mua: "))

total = Unit_price * Quantity

if(total >= 1000000):
    payable = total * 0.9
else:
    payable = total

print("Tổng tiền mà khách phải trả là: ",payable)