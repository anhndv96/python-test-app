import time
from datetime import datetime
import pytz
from colorama import Fore, Style, init

# Khởi tạo colorama
init(autoreset=True)

# Lấy múi giờ Hà Nội
vn_tz = pytz.timezone('Asia/Ho_Chi_Minh')

def get_current_time():
    return datetime.now(vn_tz).strftime("%Y-%m-%d %H:%M:%S")

def main():
    print(Fore.CYAN + Style.BRIGHT + f"[{get_current_time()}] [SYSTEM] Khởi động ứng dụng Python 3.12 test log...")
    
    counter = 1
    while True:
        current_time = get_current_time()
        
        # In log với nhiều màu sắc khác nhau
        print(Fore.GREEN + f"[{current_time}] [INFO] Vòng lặp thứ {counter}: Đang xử lý dữ liệu bình thường.")
        print(Fore.YELLOW + f"[{current_time}] [WARNING] Cảnh báo nhẹ: CPU có dấu hiệu tăng (giả lập).")
        
        if counter % 3 == 0:
            print(Fore.RED + Style.BRIGHT + f"[{current_time}] [ERROR] Lỗi kết nối tới Database (giả lập) tại vòng lặp {counter}!")
            
        counter += 1
        time.sleep(2) # Dừng 2 giây trước khi in tiếp

if __name__ == "__main__":
    main()