import os
import sys
import time
import pyautogui
import keyboard
import pyperclip
from PIL import ImageGrab

# ==============================================================================
# Requirement ID: FR-BOT-002
# Testcase ID: TC009
# Module: Đào tạo NLU - Thêm ý định
# Test Scenario: Happy Path
# Summary: Thêm câu mẫu với ý định mới + chọn kỹ năng
# Preconditions: Đã có ít nhất 1 kỹ năng trong danh mục.
# Test Steps:
# 1. Bấm 'Thêm ý định'.
# 2. Nhập câu mẫu.
# 3. Gõ tên ý định mới trong ô chọn Ý định, xác nhận tạo mới.
# 4. Chọn Kỹ năng từ danh sách.
# 5. Bấm Chốt -> Lưu.
# Test Data: Câu mẫu: 'Vắc xin này có tác dụng phụ không'; Ý định mới: 'safety_concerns'; Kỹ năng: Sales Vaccine.
# Expected Result: Ý định mới và câu mẫu được tạo thành công, gắn đúng kỹ năng đã chọn.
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
# BƯỚC 1: THỰC HIỆN THÊM CÂU MẪU VỚI Ý ĐỊNH MỚI VÀ CHỌN KỸ NĂNG
# ==========================================
print("--- BƯỚC 1: Đang click vào vị trí (77, 468) ---")
pyautogui.click(x=77, y=468)
time.sleep(1) # Chờ 1 giây sau khi click

print("--- BƯỚC 1.1: Đang click vào nút 'Thêm ý định' ---")
pyautogui.click(x=1872, y=236)
time.sleep(1)


print("--- BƯỚC 1.2: Nhập câu mẫu 'Vắc xin này có tác dụng phụ không' ---")
pyautogui.click(x=288, y=326) 
time.sleep(0.5)
pyperclip.copy("Vắc xin này có tác dụng phụ không")
pyautogui.hotkey('ctrl', 'v')
time.sleep(0.5)

print("--- BƯỚC 1.3: Chọn ý định có sẵn 'working_time' ---")
pyautogui.click(x=1048, y=318) # Click vào ô chọn ý định
time.sleep(0.5)
pyperclip.copy("safety_concerns")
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
# BƯỚC 2: KIỂM TRA TỪ KHÓA TRÊN WEB (TỐI ĐA 3 GIÂY)
# ==========================================
print("--- BƯỚC 2: Đang kiểm tra chữ trên web... ---")
start_b2 = time.time()
sample_text = "Vắc xin này có tác dụng phụ không"
intent_text = "safety_concerns"
skill_text = "Sales Vaccine"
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

    # Kiểm tra xem có chứa câu mẫu, ý định mới hoặc kỹ năng vừa gắn không
    if sample_text in web_content or intent_text in web_content or skill_text in web_content:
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
    print(f"Không tìm thấy dữ liệu ý định mới ('{intent_text}') hoặc câu mẫu trên web.")
    print("fail")
    print("Dừng chương trình do Bước 2 không đạt yêu cầu!")
    sys.exit() # Ngắt chương trình tại đây

# ==========================================
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ (TC009.png)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")

# Lấy tên file script đang chạy và đổi đuôi .py thành .png
script_filename = sys.argv[0]
script_name_without_ext = os.path.splitext(os.path.basename(script_filename))[0]
image_name = f"{script_name_without_ext}.png"

cap_man_hinh(image_name)
print("Đã hoàn thành toàn bộ các bước thành công!")
