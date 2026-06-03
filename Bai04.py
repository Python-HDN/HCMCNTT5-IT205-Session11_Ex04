# Khởi tạo danh sách sản phẩm ban đầu toàn cục (Global)
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

def main():
    # Vòng lặp chính điều hướng hệ thống bên trong hàm main
    while True:
        print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
        print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
        print("2. Bán sản phẩm cho khách hàng")
        print("3. Nhập thêm hàng vào kho")
        print("4. Xem báo cáo doanh thu")
        print("5. Thoát chương trình")
        
        choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
        
        match choice:
            case "1":
                if len(product_list) == 0:
                    print("Danh sách sản phẩm hiện đang trống.")
                else:
                    print("Danh sách sản phẩm hiện tại:")
                    for i, product in enumerate(product_list, start=1):
                        qty = product["quantity"]
                        if qty == 0:
                            status = "Hết hàng"
                        elif qty <= 5:
                            status = "Sắp hết hàng"
                        else:
                            status = "Còn hàng"
                            
                        print(f"{i}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | "
                              f"Giá: {product['price']} | Tồn kho: {product['quantity']} | "
                              f"Đã bán: {product['sold']} | Trạng thái: {status}")
                              
            case "2":
                buy_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
                
                found_product = None
                for product in product_list:
                    if product["product_id"] == buy_id:
                        found_product = product
                        break
                
                if found_product is None:
                    print("Không tìm thấy sản phẩm cần bán")
                else:
                    raw_buy_qty = input("Nhập số lượng khách mua: ").strip()
                    
                    if not raw_buy_qty.isdigit() or int(raw_buy_qty) <= 0:
                        print("Số lượng mua không hợp lệ")
                    else:
                        buy_qty = int(raw_buy_qty)
                        
                        if buy_qty > found_product["quantity"]:
                            print("Số lượng trong kho không đủ để bán")
                        else:
                            found_product["quantity"] -= buy_qty
                            found_product["sold"] += buy_qty
                            payment = buy_qty * found_product["price"]
                            print(f"Bán hàng thành công! Số tiền khách cần thanh toán: {payment} VND")
                            
            case "3":
                import_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
                
                found_product = None
                for product in product_list:
                    if product["product_id"] == import_id:
                        found_product = product
                        break
                        
                if found_product is None:
                    print("Không tìm thấy sản phẩm cần Nhập kho")
                else:
                    raw_import_qty = input("Nhập số lượng nhập thêm: ").strip()
                    
                    if not raw_import_qty.isdigit() or int(raw_import_qty) <= 0:
                        print("Số lượng Nhập kho không hợp lệ")
                    else:
                        import_qty = int(raw_import_qty)
                        found_product["quantity"] += import_qty
                        print(f"Nhập kho thành công! Tồn kho mới của sản phẩm là: {found_product['quantity']}")
                        
            case "4":
                total_revenue = 0
                max_sold = -1
                best_seller = ""
                has_sales = False
                
                for product in product_list:
                    if product["sold"] > 0:
                        has_sales = True
                        break
                
                if not has_sales:
                    print("Chưa có doanh thu phát sinh.")
                else:
                    print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
                    for i, product in enumerate(product_list, start=1):
                        item_revenue = product["price"] * product["sold"]
                        total_revenue += item_revenue
                        
                        if product["sold"] > max_sold:
                            max_sold = product["sold"]
                            best_seller = product["product_name"]
                            
                        print(f"{i}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {item_revenue}")
                    
                    print(f"\nTổng doanh thu: {total_revenue}")
                    print(f"Sản phẩm bán chạy nhất: {best_seller}")
                    
            case "5":
                print("Thoát chương trình.")
                break # Lệnh break này sẽ bẻ gãy vòng lặp while True bên trong main() để dừng ứng dụng
                
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

# Điểm kích hoạt (Entry point) của chương trình Python
if __name__ == "__main__":
    main()