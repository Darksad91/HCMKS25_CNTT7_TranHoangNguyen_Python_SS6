password = "123456"

for i in range(3):
    confirm_password = str(input("Nhập mật khẩu: "))
    if (confirm_password == password):
        print("Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu sai vui lòng nhập lại!")

if(confirm_password != password):
    print("Tài khoản đã bị khoá")
