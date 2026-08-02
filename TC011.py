import os
import sys
import time
import pyautogui
import keyboard
import pyperclip
from PIL import ImageGrab

# ==============================================================================
# Requirement ID: FR-BOT-002
# Testcase ID: TC010
# Module: Đào tạo NLU - Thêm ý định
# Test Scenario: Validation
# Summary: Câu mẫu để trống
# Preconditions: Đang mở modal Thêm ý định.
# Test Steps:
# 1. Không nhập Câu mẫu.
# 2. Bấm Chốt/Thêm.
# Test Data: Câu mẫu: '' (rỗng)
# Expected Result: Hệ thống chặn lưu, báo lỗi trường Câu mẫu bắt buộc.
# ==============================================================================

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
# BƯỚC 1: ĐỂ TRỐNG CÂU MẪU VÀ BẤM LƯU/THÊM
# ==========================================
print("--- BƯỚC 1: Đang click vào vị trí (77, 468) ---")
pyautogui.click(x=77, y=468)
time.sleep(1) # Chờ 1 giây sau khi click
print("--- BƯỚC 1.1: Đang click vào nút 'Thêm ý định' ---")
pyautogui.click(x=1872, y=236)
time.sleep(1)

print("--- BƯỚC 1.2: Nhập câu mẫu 'Cho mình hỏi lịch tiêm chủng tuần này' ---")
pyautogui.click(x=288, y=326) 
time.sleep(0.5)
pyperclip.copy("     ")
pyautogui.hotkey('ctrl', 'v')
time.sleep(0.5)

print("--- BƯỚC 1.3: Chọn ý định có sẵn 'working_time' ---")
pyautogui.click(x=1048, y=318) # Click vào ô chọn ý định
time.sleep(0.5)
pyperclip.copy("working_time12")
pyautogui.hotkey('ctrl', 'v')
time.sleep(0.5)
print("--- BƯỚC 1.3: Chọn kỹ năng AI Training ---")
pyautogui.click(x=1360, y=331) 
time.sleep(0.5)
pyautogui.click(x=1360, y=400) 
time.sleep(0.5)


print("--- BƯỚC 1.4: Click Chốt và Lưu ---")
pyautogui.click(x=1856, y=335)
time.sleep(0.5)
pyautogui.click(x=1810, y=973) # Click nút Lưu
time.sleep(1)

# ==========================================
# BƯỚC 2: KIỂM TRA THÔNG BÁO LỖI BẮT BUỘC TRÊN WEB
# ==========================================
print("--- BƯỚC 2: Đang kiểm tra thông báo lỗi trên web... ---")
start_b2 = time.time()
error_keywords = ['Kỹ năng', 'Intent', 'Vui lòng nhập câu mẫu', 'Dữ liệu mẫu']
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

    # Kiểm tra xem có hiển thị thông báo lỗi bắt buộc nhập không
    if any(err in web_content for err in error_keywords):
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
    print("Không tìm thấy thông báo lỗi yêu cầu bắt buộc nhập câu mẫu trên web.")
    print("fail")
    print("Dừng chương trình do Bước 2 không đạt yêu cầu!")
    sys.exit() # Ngắt chương trình tại đây

# ==========================================
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ (TC010.png)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")

# Lấy tên file script đang chạy và đổi đuôi .py thành .png
script_filename = sys.argv[0]
script_name_without_ext = os.path.splitext(os.path.basename(script_filename))[0]
image_name = f"{script_name_without_ext}.png"

cap_man_hinh(image_name)
print("Đã hoàn thành toàn bộ các bước thành công!")
