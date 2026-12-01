
# PHÂN TÍCH LỖI: BÁO CÁO BẢNG GIÁ

## 1. Dòng lệnh làm đổi thứ tự niêm yết

Lệnh `prices.sort(reverse=True)` làm thay đổi trực tiếp list ban đầu.

Sửa thành:

```python
return sorted(prices, reverse=True)[:k]
```

`sorted()` tạo list mới nên không ảnh hưởng list cũ.

Bộ nhớ phụ: O(n).

## 2. Chuyện gì xảy ra với ranked = prices.sort(reverse=True)?

`sort()` sắp xếp trực tiếp list và trả về `None`.

Vì vậy `ranked[:k]` gây lỗi TypeError.

## 3. Bản sao trong average_price

`copy = prices[:]` tạo thêm 100.000 phần tử nếu có 100.000 sản phẩm.

Không cần tạo bản sao vì chỉ cần tính tổng.

- Trước khi sửa: O(n).
- Sau khi sửa: O(1).

## 4. ZeroDivisionError và cách sửa

`average_price([])` gây lỗi vì chia cho 0.

Sửa bằng cách kiểm tra:

```python
if not prices:
    return None
```

## 5. discounted = prices có tạo list mới không?

Không. Hai biến cùng tham chiếu đến một list.

Lệnh `discounted[i] = ...` làm thay đổi giá niêm yết ban đầu.

## 6. Cách viết cheapest_after_discount với bộ nhớ phụ O(1)

Sử dụng:

```python
return min(p * (100 - percent) // 100 for p in prices)
```

Không cần tạo list mới vì chỉ cần tìm giá thấp nhất sau giảm giá.

Bộ nhớ phụ: O(1).

## 7. Bảng độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| top_prices | O(n log n) | O(n) |
| average_price | O(n) | O(1) |
| cheapest_after_discount | O(n) | O(1) |

Hai hàm average_price và cheapest_after_discount không tạo list mới, tiết kiệm bộ nhớ phụ.
