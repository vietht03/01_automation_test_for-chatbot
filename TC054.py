import os
import sys
import time
import pyautogui
import keyboard
import pyperclip
from PIL import ImageGrab

# ==============================================================================
# Requirement ID: FR-BOT-005
# Testcase ID: TC054
# Module: Đào tạo NLU - Huấn luyện bot
# Test Scenario: Happy Path
# Summary: Huấn luyện thành công khi đủ điều kiện tối thiểu
# Preconditions: Mỗi ý định có >=5 câu mẫu; không có phiên train nào đang chạy.
# Test Steps:
# 1. Bấm 'Huấn luyện'/'Train bot'.
#  2. Chờ tới khi hoàn tất.
# Test Data: 
# Expected Result: Trạng thái chuyển 'Đang huấn luyện' rồi 'Đã huấn luyện'; toast thành công; mô hình mới áp dụng cho runtime (AC-BOT-005).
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
# BƯỚC 1: THỰC HIỆN THAO TÁC MÔ PHỎNG CHO TC054 (HAPPY PATH)
# ==========================================
print("--- BƯỚC 1: Đang click vào menu Đào tạo kỹ năng (77, 468) ---")
pyautogui.click(x=77, y=468)
time.sleep(1)

print("--- BƯỚC 1.1: Đang click nút 'Huấn luyện' / 'Train bot' (1750, 284) ---")
pyautogui.click(x=1817, y=283)
time.sleep(1)


# ==========================================
# BƯỚC 2: KIỂM TRA KẾT QUẢ VÀ TỪ KHÓA TRÊN WEB (TỐI ĐA 3 GIÂY)
# ==========================================
print("--- BƯỚC 2: Đang kiểm tra chữ trên web... ---")
start_b2 = time.time()
target_keywords = ['Đang huấn luyện',]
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
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ (TC054.png)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")

# Lấy tên file script đang chạy và đổi đuôi .py thành .png
script_filename = sys.argv[0]
script_name_without_ext = os.path.splitext(os.path.basename(script_filename))[0]
image_name = f"{script_name_without_ext}.png"

cap_man_hinh(image_name)
print("Đã hoàn thành toàn bộ các bước thành công!")
