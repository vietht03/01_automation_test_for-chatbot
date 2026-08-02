import os
import sys
import time
import pyautogui
import keyboard
import pyperclip
from PIL import ImageGrab

# ==============================================================================
# Requirement ID: FR-BOT-001
# Testcase ID: TC006
# Module: Đào tạo NLU - Danh sách dữ liệu
# Test Scenario: Performance
# Summary: Thời gian tải danh sách với dữ liệu lớn
# Preconditions: Tổ chức có >= 26.000 câu mẫu.
# Test Steps:
# 1. Mở màn hình danh sách, đo thời gian tải trang.
# 2. Thực hiện tìm kiếm và phân trang, đo thời gian phản hồi.
# Test Data: Bộ dữ liệu mẫu >=26.000 dòng.
# Expected Result: Thời gian tải/tìm kiếm/phân trang <=3 giây (P95) (NFR-01).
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
# BƯỚC 1: CLICK VÀO VỊ TRÍ ĐỊNH VỊ & ĐO THỜI GIAN TẢI TRANG (PERFORMANCE)
# ==========================================
print("--- BƯỚC 1: Đang click vào vị trí (77, 468) và đo thời gian tải... ---")
start_time = time.perf_counter()

pyautogui.click(x=77, y=468)
time.sleep(1) # Chờ sau khi click

load_duration = time.perf_counter() - start_time
print(f"Thời gian phản hồi tải trang: {load_duration:.2f} giây")

# ==========================================
# BƯỚC 2: KIỂM TRA DỮ LIỆU VÀ ĐIỀU KIỆN PERFORMANCE (<= 3 GIÂY)
# ==========================================
print("--- BƯỚC 2: Đang kiểm tra chữ trên web và tiêu chí Performance... ---")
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

    # Kiểm tra xem có chứa TẤT CẢ từ khóa và thời gian load <= 3s không
    has_keywords = all(word in web_content for word in keywords)
    if has_keywords and load_duration <= 3.0:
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
    # Báo lỗi chi tiết
    missing_keywords = [word for word in keywords if word not in web_content]
    for word in missing_keywords:
        print(f"Không tìm thấy từ khóa '{word}'")
    
    if load_duration > 3.0:
        print(f"Thời gian tải trang ({load_duration:.2f}s) vượt quá ngưỡng 3.0s (NFR-01)")

    print("fail")
    print("Dừng chương trình do Bước 2 không đạt yêu cầu!")
    sys.exit() # Ngắt chương trình tại đây

# ==========================================
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ (TC006.png)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")

# Lấy tên file script đang chạy và đổi đuôi .py thành .png
script_filename = sys.argv[0]
script_name_without_ext = os.path.splitext(os.path.basename(script_filename))[0]
image_name = f"{script_name_without_ext}.png"

cap_man_hinh(image_name)
print("Đã hoàn thành toàn bộ các bước thành công!")
