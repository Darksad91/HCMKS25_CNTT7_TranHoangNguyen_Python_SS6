total_product = 0
valid_packages = 0

while True:
    containers = int(input("Nhập vào số lượng của từng thùng: "))
    
    if(containers < 0):
        print("Số lượng không hợp lệ, bỏ qua thùng này!")

    if(containers == 0):
        print("Chương trình hiểu là đã kiểm đếm xong và kết thúc quá trình nhập")
        break

    if(containers > 0):
        valid_packages += 1
        total_product += 1

print("Tổng số thùng hàng hợp lệ đã đếm: ",valid_packages)
print("Tổng số lượng sản phẩm thu được.", total_product)
