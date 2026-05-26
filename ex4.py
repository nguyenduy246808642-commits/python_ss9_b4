list_order = []

while True:
    print("------------ Cập nhật danh sách đơn hàng ------------")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Quay lại menu chính")

    choose = int(input("Mời bạn nhập lựa chọn: "))

    if(choose < 1 or choose > 4):
        print("Lựa chọn của bạn không hợp lệ!")
    else:
        match choose:
            case 1:
                if list_order == []:
                    print("Danh sách đơn hàng hiện tại đang trống!")
                else:
                    print("====== DANH SÁCH ĐƠN HÀNG HIỆN TẠI ======")
                    for index, (code_order, add_sttus) in enumerate(list_order, start = 1):
                        print(f"{index}. {code_order} - {add_sttus}")

            case 2:
                while True:
                    print("\n--------- CẬP NHẬT DANH SÁCH ĐƠN HÀNG ---------")
                    print("1. Thêm đơn hàng mới")
                    print("2. Sửa đơn hàng theo vị trí")
                    print("3. Xóa đơn hàng theo vị trí")
                    print("4. Quay lại menu chính")

                    choose_2 = int(input("Nhập lựa chọn vào đây: "))
                    if choose_2 < 1 or choose_2 > 4:
                        print("Lựa chọn của bạn không hợp lệ!")
                    else:
                        match choose_2:
                            case 1:
                                code_order = input("Nhập mã đơn hàng: ").strip().upper()
                                add_sttus = input("Nhập trạng thái đơn hàng (PENDING / DELIVERING / COMPLETED / CANCELLED): ").upper().strip()
                                if add_sttus != "PENDING" and add_sttus != "DELIVERING" and add_sttus != "COMPLETED" and add_sttus != "CANCELLED":
                                    print("Lựa chọn trạng thái chưa hợp lệ")
                                else:
                                    order = (f"{code_order} - {add_sttus}")

                                    print("\n============ ĐƠN HÀNG ============")
                                    print(f"{order:^30}")
                                    print("\n===================================")

                                    list_order.append((code_order, add_sttus))
                            case 2:
                                pos = int(input("Nhập vị trí cần sửa: "))
                                index = pos - 1 

                                if pos < 0 or pos > len(list_order):
                                    print("Vị trí bạn muốn sửa đang không hợp lệ!")
                                else:
                                    new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
                                    new_sttus = input("Nhập trạng thái đơn hàng mới (PENDING / DELIVERING / COMPLETED / CANCELLED): ").upper().strip()
                                    if new_sttus != "PENDING" and new_sttus != "DELIVERING" and new_sttus != "COMPLETED" and new_sttus != "CANCELLED":
                                        print("Lựa chọn trạng thái chưa hợp lệ")
                                    else:
                                        list_order[index] = (new_order, new_sttus)
                                        print("Cập nhật thành công")
                            case 3:
                                delet = int(input("Nhập vị trí muốn xóa: "))
                                index = delet - 1

                                if delet < 0 or delet > len(list_order):
                                    print("Không tồn tại đơnn hàng ở vị trí này")
                                else:
                                    x = list_order.pop(index)
                                    print(f"Đơn hàng vừa bị xóa là: {x}")

                            case 4:
                                break
            case 3:
                pending = 0
                delivering = 0
                completed = 0
                cancelled = 0

                for code_order, add_sttus in list_order:
                    if add_sttus == "PENDING":
                        pending += 1
                    elif add_sttus == "DELIVERING":
                        delivering += 1
                    elif add_sttus == "COMPLETED":
                        completed += 1
                    else:
                        cancelled += 1

                print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
                print(f"PENDING: {pending}")
                print(f"DELIVERING: {delivering}")
                print(f"COMPLETED: {completed}")
                print(f"CANCELLED: {cancelled}")
                print(f"Tổng số đơn hàng là: {len(list_order)}")
                
            case 4:
                print("Thoát chương trình")
                break

                    




                