def _validate_percent(percent):
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")
def discounted_price(price, percent):
    """Trả giá giảm, làm tròn xuống nghìn đồng và không thấp hơn 1.000đ."""
    _validate_percent(percent)

    # Chỉ dùng số nguyên: tính giá sau giảm rồi bỏ phần lẻ dưới 1.000đ.
    price_after_percent = price * (100 - percent) // 100
    rounded_price = price_after_percent // 1000 * 1000
    return max(1000, rounded_price)
def apply_discount_in_place(prices, percent):
    """Giảm giá ngay trên list prices, không tạo list mới và trả về None."""
    _validate_percent(percent)  # Kiểm tra trước vòng lặp để không sửa dở dang.

    for index in range(len(prices)):
        prices[index] = discounted_price(prices[index], percent)
def discounted_copy(prices, percent):
    """Trả list giá mới, giữ nguyên thứ tự và list prices ban đầu."""
    _validate_percent(percent)
    result = []
    for price in prices:
        result.append(discounted_price(price, percent))
    return result
def total_after_discount(prices, percent):
    """Tính tổng giá sau giảm mà không tạo list mới."""
    _validate_percent(percent)
    total = 0
    for price in prices:
        total += discounted_price(price, percent)
    return total
if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]
    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))
    preview = discounted_copy(prices, 15)
    print("Xem trước:", preview, "| giá gốc:", prices)
    print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))
    print("Áp dụng tại chỗ trả về:", apply_discount_in_place(prices, 15))
    print("Giá sau khi áp dụng:", prices)
    print("Gian hàng trống:", discounted_copy([], 15), total_after_discount([], 15))
    try:
        discounted_copy(prices, 95)
    except ValueError as error:
        print("Giảm 95%:", error)