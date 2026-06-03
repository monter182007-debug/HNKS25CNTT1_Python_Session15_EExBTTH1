inventory_stock = 100
total_revenue = 0.0

def valid(str_val):
    if str_val.startswith("-"):
        return False
    
    parts = str_val.split(".")
    if len(parts) == 1:
        return parts[0].isdigit() and int(parts[0]) > 0
    elif len(parts) == 2:
        left = parts[0] if parts[0] != "" else "0"
        right = parts[1] if parts[1] != "" else "0"
        if left.isdigit() and right.isdigit():
            return float(str_val) > 0
    return False

def add_stock(amount):
    """
    Cộng thêm số lượng sản phẩm nhập kho vào biến toàn cục.

    Parameters:
    amount (int): Số lượng sản phẩm muốn thêm vào kho (phải > 0).
    """
    global inventory_stock 
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def calculate_final_price(quantity, price):
    subtotal = quantity * price
    if subtotal >= 1000:
        discount = subtotal * 0.1
    else:
        discount = 0

    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price:.1f}")
    print(f"Tạm tính: ${subtotal:.1f}")
    print(f"Giảm giá (10%): ${discount:.1f}")
    print(f"Thuế VAT (8%): ${vat:.1f}")
    print(f"Tổng thanh toán: ${final_total:.1f}")

    return final_total

def process_sale():
    """
    Xử lý quy trình bán hàng: Kiểm tra đầu vào, kiểm tra kho 
    và cập nhật trạng thái hệ thống nếu giao dịch thành công.
    """
    global inventory_stock, total_revenue
    print("\n--- BÁN HÀNG ---")
    quantity_str = input("Nhập số lượng mua: ").strip()
    price_str = input("Nhập đơn giá ($): ").strip()

    if not (quantity_str.isdigit() and valid(price_str)):
        if quantity_str.startswith("-") or price_str.startswith("-"):
            print("Dữ liệu nhập vào phải lớn hơn 0")
        else:
            print("Lỗi: Vui lòng nhập đúng kiểu dữ liệu số")
        return
    
    quantity = int(quantity_str)
    price = float(price_str)

    if quantity <= 0 or price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return
    
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}")
        return
    
    final_total = calculate_final_price(quantity, price)
    inventory_stock -= quantity
    total_revenue += final_total
    print("Đã bán thành công!")

def print_report():
    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")

def main():
    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()   
        match choice:
            case "1":
                print("\n--- NHẬP HÀNG ---")
                amount_str = input("Nhập số lượng sản phẩm muốn thêm: ").strip()

                if not amount_str.isdigit():
                    if amount_str.startswith("-"):
                        print("Dữ liệu nhập vào phải lớn hơn 0")
                    else:
                        print("Lỗi: Vui lòng nhập một số nguyên hợp lệ")
                    continue

                amount = int(amount_str)
                if amount <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue
                    
                add_stock(amount)
            
            case "2":
                process_sale()

            case "3":
                print_report()

            case "4":
                print("Thoát chương trình. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")
            
main()