total_error = 0
while (True):
    quay = int(input("Nhập vào số lượng quầy: "))
    for i in range( 1,quay +1):
        error = int(input(f"Nhập vào số hàng lỗi của quầy thứ {i}: "))
    if error == -1: 
        break
    if error != -1:
        error += error
        total_error += error
        break
print(f"Tổng số hàng lỗi là: {total_error}")