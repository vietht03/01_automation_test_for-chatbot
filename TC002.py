import os
import sys
import time
import pyautogui
import keyboard
import pyperclip
from PIL import ImageGrab

# 1. Tạo thư mục 'autotested' nếu chưa tồn tại
output_dir = "autotested"
os.makedirs(output_dir, exist_ok=True)

def cap_man_hinh(ten_file):
    """Hàm hỗ trợ chụp và lưu ảnh vào thư mục autotested"""
    filename = os.path.join(output_dir, ten_file)
    screenshot = ImageGrab.grab()
    screenshot.save(filename)
    print(f"-> Đã lưu ảnh: {filename}")

print("Bạn có 3 giây để chuyển sang trang web...")
time.sleep(3)

# ==========================================
# BƯỚC 1: CLICK VÀO VỊ TRÍ ĐỊNH VỊ 1
# ==========================================
print("--- BƯỚC 1: Đang click vào vị trí (77, 468) ---")
pyautogui.click(x=77, y=468)
time.sleep(1) # Chờ 1 giây sau khi click

# ==========================================
# BƯỚC 1.1: CLICK VÀO VỊ TRÍ ĐỊNH VỊ 2
# ==========================================
print("--- BƯỚC 1.1: Đang click vào vị trí (1837, 973) ---")
pyautogui.click(x=1837, y=973)
time.sleep(1) # Chờ 1 giây để giao diện phản hồi

# ==========================================
# BƯỚC 2: KIỂM TRA TỪ KHÓA TRÊN WEB (TỐI ĐA 3 GIÂY)
# ==========================================
print("--- BƯỚC 2: Đang kiểm tra chữ trên web... ---")
start_b2 = time.time()
keywords = ['STT', 'Dữ liệu mẫu', 'Intent', 'Kỹ năng']
is_passed = False
web_content = ""

while time.time() - start_b2 < 3: # Chạy tối đa 3 giây
    # Bấm ESC để dừng khẩn cấp
    if keyboard.is_pressed('esc'):
        print("Đã nhận lệnh dừng từ phím ESC!")
        sys.exit()

    # Copy toàn bộ nội dung trên trang web
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.hotkey('ctrl', 'insert') 
    time.sleep(0.15)

    web_content = pyperclip.paste()

    # Kiểm tra xem có chứa TẤT CẢ từ khóa không
    if all(word in web_content for word in keywords):
        is_passed = True
        break

    time.sleep(0.3)

# Click bỏ chọn bôi đen trên trang web
pyautogui.click(x=500, y=500)
time.sleep(0.2)

# Xử lý kết quả Bước 2
if is_passed:
    print("pass")
else:
    # Báo lỗi từ thiếu, in 'fail' và dừng chương trình ngay (không chụp ảnh)
    missing_keywords = [word for word in keywords if word not in web_content]
    for word in missing_keywords:
        print(f"Không tìm thấy từ khóa '{word}'")
    
    print("fail")
    print("Dừng chương trình do Bước 2 không đạt yêu cầu!")
    sys.exit() # Ngắt chương trình tại đây

# ==========================================
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ duy nhất (TC001.png)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")
cap_man_hinh("TC002.png")
print("Đã hoàn thành toàn bộ các bước thành công!")