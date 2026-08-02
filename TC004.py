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
print("--- BƯỚC 1.1: Đang click vào vị trí (310, 284) ---")
pyautogui.click(x=310, y=284)
time.sleep(1) # Chờ 1 giây để giao diện phản hồi

# ==========================================
# BƯỚC 1.3: GÕ BÀN PHÍM CHỮ 'zxqw12345nope'
# ==========================================
search_text = "zxqw12345nope"
print(f"--- BƯỚC 1.3: Đang gõ bàn phím chữ '{search_text}' ---")
pyautogui.write(search_text, interval=0.1) # Gõ lần lượt từng ký tự với độ trễ 0.1s
time.sleep(1) # Chờ 1 giây để giao diện cập nhật kết quả

# ==========================================
# BƯỚC 1.4: CLICK RA MÀN HÌNH
# ==========================================
print("--- BƯỚC 1.4: Click ra màn hình ---")
pyautogui.click(x=500, y=500) # Click ra màn hình để bỏ chọn
time.sleep(1) # Chờ 1 giây để giao diện cập nhật kết quả

# ==========================================
# BƯỚC 2: KIỂM TRA TỪ KHÓA VÀ CHỮ 'zxqw12345nope' TRÊN WEB (TỐI ĐA 3 GIÂY)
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

    # Điều kiện PASS:
    # 1. Chứa tất cả từ khóa trong danh sách `keywords`
    # 2. Chuỗi 'zxqw12345nope' xuất hiện CHÍNH XÁC 1 lần
    has_keywords = all(word in web_content for word in keywords)
    text_count = web_content.count(search_text)

    if has_keywords and text_count == 1:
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
    # Báo chi tiết nguyên nhân không đạt
    missing_keywords = [word for word in keywords if word not in web_content]
    for word in missing_keywords:
        print(f"Không tìm thấy từ khóa '{word}'")
    
    text_count = web_content.count(search_text)
    if text_count != 1:
        print(f"Số lượng chuỗi '{search_text}' tìm thấy: {text_count} (Yêu cầu chỉ có đúng 1)")
    
    print("fail")
    print("Dừng chương trình do Bước 2 không đạt yêu cầu!")
    sys.exit() # Ngắt chương trình tại đây

# ==========================================
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ (Tên ảnh tự động đặt trùng tên script .py)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")

# Lấy tên file script đang chạy và đổi đuôi .py thành .png
script_filename = sys.argv[0]
script_name_without_ext = os.path.splitext(os.path.basename(script_filename))[0]
image_name = f"{script_name_without_ext}.png"

cap_man_hinh(image_name)
print("Đã hoàn thành toàn bộ các bước thành công!")