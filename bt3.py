# Phần 1. Báo cáo phân tích
# 1. Input của bài toán

# API:

# GET /products

# Query Parameters:

# Tham số	Kiểu	Bắt buộc	Ý nghĩa
# keyword	string	Không	Tìm sản phẩm theo tên
# max_price	float	Không	Giá tối đa của sản phẩm

# Dữ liệu:

# products = [
#     {"id": 1, "name": "Laptop", "price": 15000000},
#     {"id": 2, "name": "Mouse", "price": 200000},
#     {"id": 3, "name": "Keyboard", "price": 500000},
#     {"id": 4, "name": "Monitor", "price": 3000000}
# ]
# 2. Output mong muốn

# Trả về danh sách sản phẩm sau khi lọc theo điều kiện.

# Ví dụ:

# GET /products

# [
#   {
#     "id":1,
#     "name":"Laptop",
#     "price":15000000
#   },
#   {
#     "id":2,
#     "name":"Mouse",
#     "price":200000
#   },
#   {
#     "id":3,
#     "name":"Keyboard",
#     "price":500000
#   },
#   {
#     "id":4,
#     "name":"Monitor",
#     "price":3000000
#   }
# ]

# GET /products?keyword=mouse

# [
#   {
#     "id":2,
#     "name":"Mouse",
#     "price":200000
#   }
# ]

# GET /products?max_price=1000000

# [
#   {
#     "id":2,
#     "name":"Mouse",
#     "price":200000
#   },
#   {
#     "id":3,
#     "name":"Keyboard",
#     "price":500000
#   }
# ]

# GET /products?keyword=mouse&max_price=300000

# [
#   {
#     "id":2,
#     "name":"Mouse",
#     "price":200000
#   }
# ]

# Nếu:

# GET /products?max_price=-1

# thì:

# {
#     "detail":"max_price không được âm"
# }
# 3. Đề xuất giải pháp xử lý
# Lưu danh sách sản phẩm vào một biến products.
# Tạo API GET /products.
# Nhận hai Query Parameters:
# keyword
# max_price
# Kiểm tra:
# Nếu max_price < 0 thì trả về lỗi.
# Duyệt toàn bộ danh sách sản phẩm.
# Nếu có keyword, chỉ giữ sản phẩm có tên chứa từ khóa (không phân biệt chữ hoa/thường).
# Nếu có max_price, chỉ giữ sản phẩm có giá nhỏ hơn hoặc bằng giá tối đa.
# Trả về danh sách kết quả.
# 4. Thiết kế các bước xử lý

# Bước 1

# Khởi tạo danh sách sản phẩm.

# ↓

# Bước 2

# Nhận Query Parameters.

# ↓

# Bước 3

# Kiểm tra max_price.

# Nếu âm → báo lỗi.

# ↓

# Bước 4

# Lọc theo keyword (nếu có).

# ↓

# Bước 5

# Lọc theo max_price (nếu có).

# ↓

# Bước 6

# Trả về danh sách sản phẩm.

# Phần 2. Triển khai code
from fastapi import FastAPI, HTTPException, Query

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]


@app.get("/products")
def get_products(
    keyword: str = Query(None),
    max_price: float = Query(None)
):
    # Kiểm tra giá âm
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=400,
            detail="max_price không được âm"
        )

    result = products

    # Lọc theo tên
    if keyword is not None:
        result = [
            product for product in result
            if keyword.lower() in product["name"].lower()
        ]

    # Lọc theo giá
    if max_price is not None:
        result = [
            product for product in result
            if product["price"] <= max_price
        ]

    return result