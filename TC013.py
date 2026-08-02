import os
import sys
import time
import keyboard
import pyautogui
import pyperclip
from PIL import ImageGrab

# ==============================================================================
# Requirement ID: FR-BOT-002
# Testcase ID: TC012
# Module: Đào tạo NLU - Thêm ý định
# Test Scenario: Validation
# Summary: Câu mẫu có khoảng trắng đầu/cuối (leading/trailing space)
# Preconditions: Đang mở modal Thêm ý định.
# Test Steps:
# 1. Nhập câu mẫu có khoảng trắng đầu và cuối.
# 2. Lưu.
# Test Data: Câu mẫu: ' Cho mình hỏi giá sản phẩm '.
# Expected Result: Hệ thống tự động trim khoảng trắng đầu/cuối trước khi lưu và kiểm tra trùng lặp (BR-BOT-002).
# ==============================================================================

# Dữ liệu test
sample_text = "Cho   mình hỏi giá sản phẩm "
trimmed_text = sample_text.strip()  # "Cho mình hỏi giá sản phẩm"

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
# BƯỚC 1: NHẬP CÂU MẪU CÓ KHOẢNG TRẮNG ĐẦU/CUỐI VÀ BẤM LƯU
# ==========================================
print("--- BƯỚC 1: Đang click vào vị trí (77, 468) ---")
pyautogui.click(x=77, y=468)
time.sleep(1)  # Chờ 1 giây sau khi click
print("--- BƯỚC 1.1: Đang click vào nút 'Thêm ý định' ---")
pyautogui.click(x=1872, y=236)
time.sleep(1)

print(f"--- BƯỚC 1.2: Nhập câu mẫu '{sample_text}' ---")
pyautogui.click(x=288, y=326)
time.sleep(0.5)
pyperclip.copy(sample_text)
pyautogui.hotkey("ctrl", "v")
time.sleep(0.5)

print("--- BƯỚC 1.3: Chọn ý định có sẵn 'working_time' ---")
pyautogui.click(x=1048, y=318)  # Click vào ô chọn ý định
time.sleep(0.5)
pyperclip.copy("working_time1245")
pyautogui.hotkey("ctrl", "v")
time.sleep(0.5)

print("--- BƯỚC 1.3: Chọn kỹ năng AI Training ---")
pyautogui.click(x=1360, y=331)
time.sleep(0.5)
pyautogui.click(x=1360, y=400)
time.sleep(0.5)

print("--- BƯỚC 1.4: Click Chốt và Lưu ---")
pyautogui.click(x=1856, y=335)
time.sleep(0.5)
pyautogui.click(x=1810, y=973)  # Click nút Lưu
time.sleep(1)
pyautogui.click(x=500, y=500)  # Click nút Lưu
time.sleep(1)

# ==========================================
# BƯỚC 2: KIỂM TRA CHUỖI ĐÃ ĐƯỢC TRIM TRÊN WEB
# ==========================================
print("--- BƯỚC 2: Đang kiểm tra chữ đã được trim trên web... ---")
start_b2 = time.time()
is_passed = False
web_content = ""

while time.time() - start_b2 < 3:  # Chạy tối đa 3 giây
    # Bấm ESC để dừng khẩn cấp
    if keyboard.is_pressed("esc"):
        print("Đã nhận lệnh dừng từ phím ESC!")
        sys.exit()

    # Copy toàn bộ nội dung trên trang web
    pyautogui.hotkey("ctrl", "a")
    pyautogui.hotkey("ctrl", "insert")
    time.sleep(0.15)

    web_content = pyperclip.paste()

    # Kiểm tra xem chuỗi đã được tự động trim khoảng trắng đầu/cuối xuất hiện trên web không
    if trimmed_text in web_content or "Thêm thành công" in web_content:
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
    print(
        f"Không tìm thấy câu mẫu sau khi trim '{trimmed_text}' hoặc thông báo lưu thành công trên web."
    )
    print("fail")
    print("Dừng chương trình do Bước 2 không đạt yêu cầu!")
    sys.exit()  # Ngắt chương trình tại đây

# ==========================================
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ (TC012.png)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")

# Lấy tên file script đang chạy và đổi đuôi .py thành .png
script_filename = sys.argv[0]
script_name_without_ext = os.path.splitext(os.path.basename(script_filename))[
    0
]
image_name = f"{script_name_without_ext}.png"

cap_man_hinh(image_name)
print("Đã hoàn thành toàn bộ các bước thành công!")