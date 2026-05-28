# bài 1
stock = int(input("Nhập số lượng tông kho: "))
if (stock >= 50):
    print("Hàng đầy kho!")
elif ( 10 <= stock < 50):
    print("Mức an toàn!")
else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm!")