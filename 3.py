inventory = ["Kiếm gỗ", "Bình máu nhỏ", "Bản đồ", "Thịt nướng"]

MAX_CAPACITY = 7

while True:

    print("\n========== RPG INVENTORY SYSTEM ==========")
    print("1. Kiểm tra túi đồ")
    print("2. Nhặt vật phẩm mới")
    print("3. Sử dụng / Vứt bỏ vật phẩm")
    print("4. Quản lý túi đồ")
    print("5. Thoát game")
    print("==========================================")

    choice = input("Nhập lựa chọn của bạn: ").strip()
    # CHỨC NĂNG 1: KIỂM TRA TÚI ĐỒ
    if choice == "1":
        print("\n===== TÚI ĐỒ HIỆN TẠI =====")
        print(f"Đang chứa: {len(inventory)}/{MAX_CAPACITY} vật phẩm")

        if len(inventory) == 0:
            print("Túi đồ hiện đang trống!")

        else:
            for index, item in enumerate(inventory, start=1):
                print(f"{index}. {item}")

            print("\n2 vật phẩm ở đáy túi:")

            if len(inventory) >= 2:
                print(f"- {inventory[-2]}")
                print(f"- {inventory[-1]}")
            else:
                print(f"- {inventory[-1]}")   
    # CHỨC NĂNG 2: NHẶT VẬT PHẨM    
    elif choice == "2":
        print("\n===== NHẶT VẬT PHẨM =====")

        if len(inventory) >= MAX_CAPACITY:
            print("Túi đồ đã đầy! Vui lòng vứt bớt đồ trước khi nhặt thêm.")

        else:
            item_name = input("Nhập tên vật phẩm mới: ").strip()

            if item_name == "":
                print("Tên vật phẩm không được để trống!")

            else:
                inventory.append(item_name)
                print(f"Bạn đã nhặt được [{item_name}]!")    
    # CHỨC NĂNG 3: SỬ DỤNG / VỨT BỎ    
    elif choice == "3":
        print("\n===== SỬ DỤNG / VỨT BỎ =====")
        print("A. Sử dụng vật phẩm đầu tiên")
        print("B. Vứt bỏ vật phẩm chỉ định")

        sub_choice = input("Chọn chức năng (A/B): ").strip().upper()
        if sub_choice == "A":
            if len(inventory) == 0:
                print("Túi đồ trống, không có gì để sử dụng!")
            else:
                used_item = inventory.pop(0)
                print(f"Bạn đã sử dụng [{used_item}]")

        elif sub_choice == "B":
            if len(inventory) == 0:
                print("Túi đồ hiện đang trống!")
            else:
                item_name = input("Nhập tên vật phẩm muốn vứt: ").strip()

                if item_name == "":
                    print("Tên vật phẩm không được để trống!")
                elif item_name in inventory:
                    inventory.remove(item_name)
                    print(f"Đã vứt bỏ [{item_name}] khỏi túi đồ.")
                else:
                    print("Vật phẩm này không tồn tại trong túi đồ.")
        else:
            print("Lựa chọn không hợp lệ!")
    # CHỨC NĂNG 4: QUẢN LÝ TÚI ĐỒ   
    elif choice == "4":
        print("\n===== QUẢN LÝ TÚI ĐỒ =====")
        print("1. Sắp xếp túi đồ")
        print("2. Xóa sạch túi đồ")

        sub_choice = input("Chọn chức năng: ").strip()

        if sub_choice == "1":
            inventory.sort()
            print("Đã sắp xếp túi đồ theo bảng chữ cái.")
        elif sub_choice == "2":
            inventory.clear()
            print("Túi đồ của bạn đã trống rỗng!")
        else:
            print("Lựa chọn không hợp lệ!")
    # CHỨC NĂNG 5: THOÁT GAME   
    elif choice == "5":
        print("\nĐang lưu dữ liệu...")
        print("Thoát game thành công!")
        break
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 5.")