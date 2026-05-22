# Bai 1
unit_price = float(input("Nhập vào đơn giá của sản phẩm: "))
quantity = int(input("Nhập vào số lượng của sản phẩm: "))

total_money = unit_price*quantity

if total_money >= 1000000 :
    after_money = total_money*0.9
else :
    after_money  = total_money

print(f"Tổng tiền ban đầu: {total_money:} VNĐ")
print(f"Số tiền khách phải thanh toán: {after_money:} VNĐ")

# Bai 2
password = 123456
max_turn = 3
turn = 1
while turn <= max_turn :
    guess = int(input(f"lượt nhập thứ {turn} nhập mật khẩu của bạn: "))

    if guess == password :
        print("Đăng nhập thành công!")
        break
    else :
        print("Mật khẩu sai, vui lòng nhập lại!")
    turn += 1

if turn > max_turn :
    print("Tài khoản đã bị khóa!")   

# Bai 3
total_product = 0
quantity_posible = 0

while True:
    quantity_posible = int(input("Nhập vào số thùng hàng: "))

    if quantity_posible < 0 :
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    elif quantity_posible == 0:
        break
    total_product += quantity_posible
    quantity_posible += 1

    print("Tổng số thùng hàng đã đếm: ",total_product)
    print("Tổng số sản phẩm thu được: ",quantity_posible)