from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"}
]


'''
Câu 1:
 Endpoint hiện tại trong source code là:
 GET /student

 Câu 2:
 Vì sao gọi GET /students bị lỗi 404 Not Found?
 Vì source code chỉ khai báo endpoint "/student",
 không có endpoint "/students", nên FastAPI không tìm thấy route phù hợp.

 Câu 3:
 Vì sao endpoint "/student" chưa phù hợp?
 Vì "/student" (số ít) thường dùng cho một sinh viên.
 Yêu cầu nghiệp vụ là lấy danh sách sinh viên nên endpoint nên đặt là "/students".

 Câu 4:
 Vì sao "return students[0]" chưa đúng?
 Vì students[0] chỉ trả về sinh viên đầu tiên,
 trong khi yêu cầu là trả về toàn bộ danh sách sinh viên.

 Câu 5:
 API đúng theo yêu cầu khách hàng là:
 GET /students



 Đã sửa:
 1. Đổi endpoint từ "/student" thành "/students".
 2. Đổi tên hàm thành get_students() để đúng ý nghĩa.
 3. Trả về toàn bộ danh sách bằng "return students".
'''

@app.get("/students")
def get_students():
    return students
