import os
import sys
import time
import pyautogui
import keyboard
import pyperclip
from PIL import ImageGrab

# ==============================================================================
# Requirement ID: FR-BOT-001
# Testcase ID: TC007
# Module: Đào tạo NLU - Danh sách dữ liệu
# Test Scenario: UI
# Summary: Hiển thị khu vực thao tác và trạng thái huấn luyện
# Preconditions: Đã ở màn hình danh sách.
# Test Steps:
# 1. Quan sát khu vực đầu trang.
# Test Data: 
# Expected Result: Hiển thị đầy đủ nút Sửa đổi, Tải lên, Thêm ý định và nút/trạng thái Huấn luyện (Huấn luyện/Train bot/Đang huấn luyện/Đã huấn luyện) (UI-01, UI-05).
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
# BƯỚC 1: CLICK VÀO VỊ TRÍ ĐỊNH VỊ MÀN HÌNH DANH SÁCH
# ==========================================
print("--- BƯỚC 1: Đang click vào vị trí (77, 468) ---")
pyautogui.click(x=77, y=468)
time.sleep(1) # Chờ 1 giây sau khi click

# ==========================================
# BƯỚC 2: KIỂM TRA KHU VỰC THAO TÁC VÀ TRẠNG THÁI HUẤN LUYỆN TRÊN WEB
# ==========================================
print("--- BƯỚC 2: Đang kiểm tra chữ trên web... ---")
start_b2 = time.time()
required_buttons = ['Sửa đổi', 'Tải lên', 'Thêm Intent']
train_status_keywords = ['Huấn luyện']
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

    # Điều kiện PASS:
    # 1. Chứa tất cả các nút thao tác bắt buộc ('Sửa đổi', 'Tải lên', 'Thêm ý định')
    # 2. Chứa ít nhất một trong các từ chỉ trạng thái/nút Huấn luyện
    has_required_buttons = all(btn in web_content for btn in required_buttons)
    has_train_status = any(status in web_content for status in train_status_keywords)

    if has_required_buttons and has_train_status:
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
    # Báo chi tiết các nút/trạng thái thiếu
    missing_buttons = [btn for btn in required_buttons if btn not in web_content]
    for btn in missing_buttons:
        print(f"Không tìm thấy nút thao tác: '{btn}'")
    
    if not any(status in web_content for status in train_status_keywords):
        print("Không tìm thấy nút hoặc trạng thái Huấn luyện (Huấn luyện/Train bot/Đang huấn luyện/Đã huấn luyện)")

    print("fail")
    print("Dừng chương trình do Bước 2 không đạt yêu cầu!")
    sys.exit() # Ngắt chương trình tại đây

# ==========================================
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ (TC007.png)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")

# Lấy tên file script đang chạy và đổi đuôi .py thành .png
script_filename = sys.argv[0]
script_name_without_ext = os.path.splitext(os.path.basename(script_filename))[0]
image_name = f"{script_name_without_ext}.png"

cap_man_hinh(image_name)
print("Đã hoàn thành toàn bộ các bước thành công!")
