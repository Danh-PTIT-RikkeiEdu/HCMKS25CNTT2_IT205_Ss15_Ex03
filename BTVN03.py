available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

def validate_positive_integer(input_str):
    input_str = input_str.strip()
    if input_str.isdigit():
        value = int(input_str)
        if value > 0:
            return value
    return None


def calculate_ticket_fare(quantity, ticket_class):
    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = ticket_price * quantity
    airport_fee = subtotal * 0.05
    total_payable = subtotal + airport_fee

    return total_payable


def process_booking(quantity, total_payable, class_name):
    global available_seats, flight_revenue

    # Bẫy 1 — Kiểm tra nếu không đủ ghế trống
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn [{available_seats}] chỗ trống.")
        return

    # Nếu đủ ghế -> Tiến hành cập nhật biến toàn cục
    available_seats -= quantity
    flight_revenue += total_payable

    # In hóa đơn xác nhận thành công
    ticket_price_raw = BASE_PRICE if class_name == "Economy" else BASE_PRICE * 1.5
    print("-> Xác nhận đặt chỗ:")
    print(f"   Số lượng: {quantity} | Hạng: {class_name}")
    print(f"   Tạm tính: ${ticket_price_raw * quantity:.1f}")
    print(f"   Phí dịch vụ (5%): ${(ticket_price_raw * quantity) * 0.05:.1f}")
    print(f"   Tổng thanh toán: ${total_payable:.1f}")
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")

def refund_ticket(quantity):
    global available_seats, flight_revenue

    if available_seats + quantity > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return None

    refund_amount = quantity * BASE_PRICE * 0.8

    available_seats += quantity
    flight_revenue -= refund_amount

    return refund_amount

def display_flight_status():
    booked_seats = 50 - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print("Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")


def main():
    while True:
        print("""
============= SKYBOOKING SYSTEM =============
Chuyến bay: VN2026 | Khởi hành: Hà Nội
1. Đặt vé máy bay
2. Hủy vé & Hoàn tiền
3. Xem tình trạng chuyến bay
4. Đóng hệ thống
=============================================""")
        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case '1':
                print("\n--- ĐẶT VÉ MÁY BAY ---")

                # Vòng lặp bắt bẫy nhập số lượng vé
                while True:
                    qty_str = input("Nhập số lượng vé: ")
                    quantity = validate_positive_integer(qty_str)
                    if quantity is not None:
                        break
                    print("Số lượng vé không hợp lệ! Phải là số nguyên dương lớn hơn 0.")

                # Vòng lặp bắt bẫy nhập hạng vé
                while True:
                    class_str = input("Chọn hạng vé (1: Economy, 2: Business): ").strip()
                    if class_str in ['1', '2']:
                        ticket_class = int(class_str)
                        break
                    print("Hạng vé không hợp lệ! Vui lòng chỉ chọn 1 hoặc 2.")

                # Gọi hàm tính tiền (Nhận giá trị trả về qua lệnh return)
                total_payable = calculate_ticket_fare(quantity, ticket_class)

                # Gọi hàm xử lý cập nhật hệ thống và trừ ghế
                class_name = "Economy" if ticket_class == 1 else "Business"
                process_booking(quantity, total_payable, class_name)

            case '2':
                print("\n--- HỦY VÉ & HOÀN TIỀN ---")

                while True:
                    qty_str = input("Nhập số lượng vé muốn hủy: ")
                    quantity = validate_positive_integer(qty_str)

                    if quantity is not None:
                        break

                    print("Số lượng vé không hợp lệ! Phải là số nguyên dương lớn hơn 0.")

                refund_amount = refund_ticket(quantity)

                if refund_amount is not None:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount:.1f} (80% giá cơ bản).")
                    print(f"Ghế trống hiện tại: {available_seats}")

            case '3':
                display_flight_status()

            case '4':
                print("Cảm ơn bạn đã sử dụng hệ thống SkyBooking!")
                break
              
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại 1 hoặc 2!")


main()