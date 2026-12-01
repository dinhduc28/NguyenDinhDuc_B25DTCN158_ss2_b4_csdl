# PHÂN TÍCH LỖI
#
# 1. prices.sort(reverse=True) làm thay đổi trực tiếp list prices.
# Sửa bằng sorted(prices, reverse=True) để tạo list mới.
# Bộ nhớ phụ: O(n).
#
# 2. Nếu viết ranked = prices.sort(reverse=True) thì ranked = None
# vì sort() sắp xếp tại chỗ và không trả về list.
#
# 3. copy = prices[:] tạo thêm n phần tử.
# Với 100.000 sản phẩm sẽ tạo thêm 100.000 phần tử.
# Không cần tạo bản sao, duyệt trực tiếp prices.
# Bộ nhớ giảm từ O(n) xuống O(1).
#
# 4. average_price([]) bị ZeroDivisionError vì chia cho 0.
# Cần kiểm tra list rỗng và trả về None.
#
# 5. discounted = prices không tạo list mới.
# discounted và prices cùng trỏ đến một list.
# Dòng discounted[i] = ... làm thay đổi prices.
#
# 6. cheapest_after_discount không cần tạo list mới.
# Chỉ cần tính từng giá sau giảm và tìm giá nhỏ nhất.
# Bộ nhớ phụ O(1).
#
# Độ phức tạp:
# top_prices: O(n log n), bộ nhớ O(n)
# average_price: O(n), bộ nhớ O(1)
# cheapest_after_discount: O(n), bộ nhớ O(1)


def top_prices(prices, k):
    ranked = sorted(prices, reverse=True)
    return ranked[:k]


def average_price(prices):
    if len(prices) == 0:
        return None

    total = 0
    for p in prices:
        total += p

    return total / len(prices)


def cheapest_after_discount(prices, percent):
    if len(prices) == 0:
        return None

    cheapest = prices[0] * (100 - percent) // 100

    for p in prices:
        discounted = p * (100 - percent) // 100
        if discounted < cheapest:
            cheapest = discounted

    return cheapest


prices = [259000, 99000, 1490000, 459000, 189000]

print("Giá niêm yết:", prices)
print("3 giá cao nhất:", top_prices(prices, 3))
print("Giá niêm yết sau khi lập top:", prices)
print("Giá trung bình:", average_price(prices))
print("Rẻ nhất sau khi giảm 10%:", cheapest_after_discount(prices, 10))
print("Giá niêm yết sau khi tính giảm giá:", prices)
print("Giá trung bình của gian hàng mới:", average_price([]))