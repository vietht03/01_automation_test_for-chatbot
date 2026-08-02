import os
import sys
import time
import pyautogui
import keyboard
import pyperclip
from PIL import ImageGrab

# ==============================================================================
# Requirement ID: FR-BOT-006
# Testcase ID: TC075
# Module: Runtime - Phân loại & xác định kỹ năng
# Test Scenario: Boundary
# Summary: Tin nhắn có độ tin cậy ở ngưỡng biên (Assumption)
# Preconditions: Giả định hệ thống có ngưỡng confidence để xác định 'đủ tin cậy'.
# Test Steps:
# 1. Gửi tin nhắn có độ tin cậy dự đoán gần sát ngưỡng (cần phối hợp Dev để mô phỏng).
# Test Data: Assumption: cần tài liệu kỹ thuật BR-BOT-006 để xác định giá trị cụ thể.
# Expected Result: Ghi nhận Assumption; cần Dev cung cấp tiêu chí kỹ thuật để kiểm thử chính xác hành vi tại ngưỡng biên.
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
# BƯỚC 1: THỰC HIỆN THAO TÁC MÔ PHỎNG CHO TC075 (BOUNDARY)
# ==========================================
print("--- BƯỚC 1: Đang mở cửa sổ Chatbot Runtime / Giám sát hội thoại (77, 600) ---")
pyautogui.click(x=77, y=600)
time.sleep(1)

print("--- BƯỚC 1.2: Nhập dữ liệu thử nghiệm: Assumption: cần tài liệu kỹ thuật BR-BOT-006 để xác định giá ---")
pyautogui.click(x=600, y=400)
time.sleep(0.3)
pyperclip.copy("""Assumption: cần tài liệu kỹ thuật BR-BOT-006 để xác định giá trị cụ thể.""")
pyautogui.hotkey('ctrl', 'v')
time.sleep(0.5)

print("--- BƯỚC 1.3: Xác nhận / Bấm nút Lưu/Thực hiện ---")
pyautogui.click(x=1200, y=650)
time.sleep(1)

# ==========================================
# BƯỚC 2: KIỂM TRA KẾT QUẢ VÀ TỪ KHÓA TRÊN WEB (TỐI ĐA 3 GIÂY)
# ==========================================
print("--- BƯỚC 2: Đang kiểm tra chữ trên web... ---")
start_b2 = time.time()
target_keywords = ['STT', 'Intent', 'Kỹ năng', 'Danh sách', 'Trạng thái']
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
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ (TC075.png)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")

# Lấy tên file script đang chạy và đổi đuôi .py thành .png
script_filename = sys.argv[0]
script_name_without_ext = os.path.splitext(os.path.basename(script_filename))[0]
image_name = f"{script_name_without_ext}.png"

cap_man_hinh(image_name)
print("Đã hoàn thành toàn bộ các bước thành công!")
