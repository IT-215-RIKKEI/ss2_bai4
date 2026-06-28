# Phần 1: Phân tích Input/Output
# Input của bài toán là gì?
# Input là danh sách sách:
# books = [
# {"id": 1, "title": "Python Basic", "quantity": 12},
# {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
# {"id": 3, "title": "Clean Code", "quantity": 5},
# {"id": 4, "title": "Database Design", "quantity": 0},
# {"id": 5, "title": "Web API Design", "quantity": 20}
# ]
# Output mong muốn là gì?
# API trả về một đối tượng JSON gồm hai trường:
# message: Thông báo kết quả.
# data: Danh sách các sách sắp hết hàng.
# Nếu không có sách nào sắp hết hàng thì trả về:
# {
# "message": "Không có sách nào sắp hết hàng",
# "data": []
# }
# Điều kiện để xác định sách sắp hết hàng là gì?
# Một quyển sách được xem là sắp hết hàng khi:
# quantity <= 5
# Ngoài ra, nếu sách thiếu trường quantity hoặc quantity < 0 thì bỏ qua vì dữ liệu không hợp lệ.
# Phần 2: Đề xuất 2 giải pháp
# Giải pháp 1: Sử dụng vòng lặp for
# Duyệt từng quyển sách bằng vòng lặp for. Kiểm tra sách có trường quantity hay không, nếu không có thì bỏ qua. Nếu quantity < 0 thì tiếp tục bỏ qua. Nếu quantity <= 5 thì thêm vào danh sách kết quả.
# Giải pháp 2: Sử dụng List Comprehension
# Sử dụng List Comprehension để lọc các sách có trường quantity, có giá trị không âm và nhỏ hơn hoặc bằng 5 trong một dòng lệnh.
# Lựa chọn giải pháp
# Chọn giải pháp sử dụng vòng lặp for vì dễ đọc, dễ hiểu, thuận tiện khi kiểm tra các trường hợp dữ liệu thiếu hoặc không hợp lệ và dễ mở rộng khi cần bổ sung thêm điều kiện trong tương lai.


#code
from fastapi import FastAPI

app = FastAPI()

books = [
{"id": 1, "title": "Python Basic", "quantity": 12},
{"id": 2, "title": "FastAPI Beginner", "quantity": 3},
{"id": 3, "title": "Clean Code", "quantity": 5},
{"id": 4, "title": "Database Design", "quantity": 0},
{"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []

    for book in books:
        if "quantity" not in book:
            continue
        if book["quantity"] < 0:
            continue
        if book["quantity"] <= 5:
            low_stock_books.append(book)

    if len(low_stock_books) == 0:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }