# Sử dụng image Python 3.12 bản nhẹ nhất
FROM python:3.12-slim

# Thiết lập thư mục làm việc trong container
WORKDIR /app

# Copy riêng file requirements để tận dụng cache
COPY requirements.txt .

# Cài đặt thư viện. 
# (TÙY CHỈNH OFFLINE: Thêm tham số -i http://<IP-Máy-Chủ-Thư-Viện-Nội-Bộ>/simple nếu cần)
RUN pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ mã nguồn vào
COPY . .

# Lệnh chạy ứng dụng
# Tham số -u (unbuffered) giúp log đẩy thẳng ra console của Docker ngay lập tức
CMD ["python", "-u", "main.py"]