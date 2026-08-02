import os
import sys
import time
import pyautogui
import keyboard
import pyperclip
from PIL import ImageGrab

# ==============================================================================
# Requirement ID: FR-BOT-002
# Testcase ID: TC015
# Module: Đào tạo NLU - Thêm ý định
# Test Scenario: Negative
# Summary: Câu mẫu trùng nhưng khác hoa/thường
# Preconditions: Đã tồn tại câu mẫu 'Cho mình hỏi giờ làm việc'.
# Test Steps:
# 1. Nhập 'CHO MÌNH HỎI GIỜ LÀM VIỆC'.
# 2. Lưu.
# Test Data: Câu mẫu viết HOA toàn bộ.
# Expected Result: Hệ thống nhận diện trùng lặp sau chuẩn hóa hoa/thường, báo lỗi không lưu.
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
# BƯỚC 1: NHẬP CÂU MẪU VIẾT HOA TOÀN BỘ VÀ BẤM LƯU
# ==========================================
print("--- BƯỚC 1: Đang click vào vị trí (77, 468) ---")
pyautogui.click(x=77, y=468)
time.sleep(1) # Chờ 1 giây sau khi click

print("--- BƯỚC 1.1: Đang click vào nút 'Thêm ý định' ---")
pyautogui.click(x=1650, y=284)
time.sleep(1)

uppercase_text = "CHO MÌNH HỎI GIỜ LÀM VIỆC"

print(f"--- BƯỚC 1.2: Nhập câu mẫu viết HOA trùng lặp '{uppercase_text}' ---")
pyautogui.click(x=600, y=400)
time.sleep(0.3)
pyperclip.copy(uppercase_text)
pyautogui.hotkey('ctrl', 'v')
time.sleep(0.5)

print("--- BƯỚC 1.3: Chọn ý định và bấm Lưu ---")
pyautogui.click(x=600, y=480)
time.sleep(0.5)
pyperclip.copy("working_time")
pyautogui.hotkey('ctrl', 'v')
time.sleep(0.5)

pyautogui.click(x=1200, y=480) # Click icon Chốt
time.sleep(0.5)
pyautogui.click(x=1200, y=650) # Click nút Lưu
time.sleep(1)

# ==========================================
# BƯỚC 2: KIỂM TRA THÔNG BÁO LỖI TRÙNG LẶP (CASE-INSENSITIVE) TRÊN WEB
# ==========================================
print("--- BƯỚC 2: Đang kiểm tra thông báo lỗi trùng lặp (không phân biệt hoa/thường) trên web... ---")
start_b2 = time.time()
error_keywords = ['trùng', 'đã tồn tại', 'Câu mẫu đã tồn tại', 'Duplicate']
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

    # Kiểm tra xem có nhận diện trùng lặp hoa/thường và báo lỗi không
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
    print(f"Không tìm thấy thông báo lỗi trùng lặp khi nhập câu mẫu viết HOA '{uppercase_text}'.")
    print("fail")
    print("Dừng chương trình do Bước 2 không đạt yêu cầu!")
    sys.exit() # Ngắt chương trình tại đây

# ==========================================
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ (TC015.png)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")

# Lấy tên file script đang chạy và đổi đuôi .py thành .png
script_filename = sys.argv[0]
script_name_without_ext = os.path.splitext(os.path.basename(script_filename))[0]
image_name = f"{script_name_without_ext}.png"

cap_man_hinh(image_name)
print("Đã hoàn thành toàn bộ các bước thành công!")
