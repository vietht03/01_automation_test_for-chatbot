import os
import sys
import time
import pyautogui
import keyboard
import pyperclip
from PIL import ImageGrab

# ==============================================================================
# Requirement ID: FR-BOT-002
# Testcase ID: TC026
# Module: Đào tạo NLU - Thêm ý định
# Test Scenario: Alternate Flow
# Summary: Hủy thao tác Thêm ý định giữa chừng
# Preconditions: Đang mở modal Thêm ý định, đã nhập dữ liệu.
# Test Steps:
# 1. Nhập Câu mẫu/Ý định/Kỹ năng.
#  2. Bấm 'Hủy'.
# Test Data: Câu mẫu bất kỳ.
# Expected Result: Modal đóng, quay lại danh sách ý định, không lưu thay đổi (AF-1).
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
# BƯỚC 1: THỰC HIỆN THAO TÁC MÔ PHỎNG CHO TC026 (ALTERNATE FLOW)
# ==========================================
print("--- BƯỚC 1: Đang click vào vị trí (77, 468) ---")
pyautogui.click(x=77, y=468)
time.sleep(1)  # Chờ 1 giây sau khi click
print("--- BƯỚC 1.1: Đang click vào nút 'Thêm ý định' ---")
pyautogui.click(x=1872, y=236)
time.sleep(1)

print(f"--- BƯỚC 1.2: Nhập câu mẫu ---")
pyautogui.click(x=288, y=326)
time.sleep(0.5)
pyperclip.copy('can i buy vaccine for my child?')
pyautogui.hotkey("ctrl", "v")
time.sleep(0.5)

print("--- BƯỚC 1.3: Chọn ý định có sẵn 'working_time' ---")
pyautogui.click(x=1048, y=318)  # Click vào ô chọn ý định
time.sleep(0.5)
pyperclip.copy("working_time")
pyautogui.hotkey("ctrl", "v")
time.sleep(0.5)


# print("--- BƯỚC 1.3: Chọn kỹ năng AI Training ---")
# pyautogui.click(x=1360, y=331)
# time.sleep(0.5)
# pyautogui.click(x=1360, y=400)
# time.sleep(0.5)

# print("--- BƯỚC 1.4: Click Chốt và Lưu ---")
# pyautogui.click(x=1856, y=335)
# time.sleep(0.5)
# pyautogui.click(x=1810, y=973)  # Click nút Lưu
# time.sleep(1)

pyautogui.click(x=1690, y=973) # Click nút hủy
time.sleep(1)
pyautogui.click(x=1072, y=638) # Click nút hủy khong
time.sleep(1)
pyautogui.click(x=500, y=500)  # Click nút Lưu
time.sleep(1)

# ==========================================
# BƯỚC 2: KIỂM TRA KẾT QUẢ VÀ TỪ KHÓA TRÊN WEB (TỐI ĐA 3 GIÂY)
# ==========================================
print("--- BƯỚC 2: Đang kiểm tra chữ trên web... ---")
start_b2 = time.time()
target_keywords = ['STT', 'Intent', 'Kỹ năng', 'Dữ liệu mẫu']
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

    # Kiểm tra xem có chứa từ khóa phù hợp với kết quả kỳ vọng không
    if any(word in web_content for word in target_keywords):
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
    print(f"Không tìm thấy từ khóa kỳ vọng nào trong danh sách: {target_keywords} trên trang web.")
    print("fail")
    print("Dừng chương trình do Bước 2 không đạt yêu cầu!")
    sys.exit() # Ngắt chương trình tại đây

# ==========================================
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ (TC026.png)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")

# Lấy tên file script đang chạy và đổi đuôi .py thành .png
script_filename = sys.argv[0]
script_name_without_ext = os.path.splitext(os.path.basename(script_filename))[0]
image_name = f"{script_name_without_ext}.png"

cap_man_hinh(image_name)
print("Đã hoàn thành toàn bộ các bước thành công!")
