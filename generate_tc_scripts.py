import json
import os
import re

json_path = r"c:\Users\Administrator\Desktop\03\AntBot_TestCases.json"
output_dir = r"c:\Users\Administrator\Desktop\03"

with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

test_cases = data.get("3. Test Cases", [])

def format_comment_block(tc):
    req_id = tc.get("Requirement ID", "")
    tc_id = tc.get("Testcase ID", "")
    module = tc.get("Module", "")
    scenario = tc.get("Test Scenario", "")
    summary = tc.get("Summary", "")
    preconditions = tc.get("Preconditions", "")
    steps = tc.get("Test Steps", "").replace("\n", "\n# ")
    test_data = tc.get("Test Data", "")
    expected = tc.get("Expected Result", "")
    
    return f"""# ==============================================================================
# Requirement ID: {req_id}
# Testcase ID: {tc_id}
# Module: {module}
# Test Scenario: {scenario}
# Summary: {summary}
# Preconditions: {preconditions}
# Test Steps:
# {steps}
# Test Data: {test_data}
# Expected Result: {expected}
# ==============================================================================
"""

def generate_script_code(tc):
    tc_id = tc.get("Testcase ID", "")
    scenario = tc.get("Test Scenario", "")
    summary = tc.get("Summary", "")
    module = tc.get("Module", "")
    test_data = tc.get("Test Data", "")
    expected = tc.get("Expected Result", "")
    
    comment_header = format_comment_block(tc)
    
    # Custom step 1 & step 2 logic based on scenario and module
    step1_desc = f"THỰC HIỆN THAO TÁC MÔ PHỎNG CHO {tc_id} ({scenario.upper()})"
    step1_actions = []
    
    # Coordinates & basic clicks
    if "Đào tạo NLU - Thêm ý định" in module:
        step1_actions.append("print(\"--- BƯỚC 1: Đang click vào menu Đào tạo kỹ năng (77, 468) ---\")\npyautogui.click(x=77, y=468)\ntime.sleep(1)")
        step1_actions.append("print(\"--- BƯỚC 1.1: Đang click nút 'Thêm ý định' (1650, 284) ---\")\npyautogui.click(x=1650, y=284)\ntime.sleep(1)")
    elif "Sửa ý định" in module:
        step1_actions.append("print(\"--- BƯỚC 1: Đang click vào menu Đào tạo kỹ năng (77, 468) ---\")\npyautogui.click(x=77, y=468)\ntime.sleep(1)")
        step1_actions.append("print(\"--- BƯỚC 1.1: Đang click nút 'Sửa đổi' (1500, 284) ---\")\npyautogui.click(x=1500, y=284)\ntime.sleep(1)")
    elif "Tải lên" in module:
        step1_actions.append("print(\"--- BƯỚC 1: Đang click vào menu Đào tạo kỹ năng (77, 468) ---\")\npyautogui.click(x=77, y=468)\ntime.sleep(1)")
        step1_actions.append("print(\"--- BƯỚC 1.1: Đang click nút 'Tải lên' (1580, 284) ---\")\npyautogui.click(x=1580, y=284)\ntime.sleep(1)")
    elif "Huấn luyện bot" in module:
        step1_actions.append("print(\"--- BƯỚC 1: Đang click vào menu Đào tạo kỹ năng (77, 468) ---\")\npyautogui.click(x=77, y=468)\ntime.sleep(1)")
        step1_actions.append("print(\"--- BƯỚC 1.1: Đang click nút 'Huấn luyện' / 'Train bot' (1750, 284) ---\")\npyautogui.click(x=1750, y=284)\ntime.sleep(1)")
    elif "Quản lý Kỹ năng" in module:
        step1_actions.append("print(\"--- BƯỚC 1: Đang click vào menu Quản lý Kỹ năng (77, 520) ---\")\npyautogui.click(x=77, y=520)\ntime.sleep(1)")
        if "Tạo" in module:
            step1_actions.append("print(\"--- BƯỚC 1.1: Đang click nút 'Tạo kỹ năng' (1650, 284) ---\")\npyautogui.click(x=1650, y=284)\ntime.sleep(1)")
    elif "Runtime" in module:
        step1_actions.append("print(\"--- BƯỚC 1: Đang mở cửa sổ Chatbot Runtime / Giám sát hội thoại (77, 600) ---\")\npyautogui.click(x=77, y=600)\ntime.sleep(1)")
    else:
        step1_actions.append("print(\"--- BƯỚC 1: Đang click vào vị trí định vị (77, 468) ---\")\npyautogui.click(x=77, y=468)\ntime.sleep(1)")

    # Detail input / measurement for step 1
    perf_measure = ""
    if scenario == "Performance":
        perf_measure = "start_time = time.perf_counter()\n"
        step1_actions.append("elapsed_time = time.perf_counter() - start_time\nprint(f\"Thời gian phản hồi/thực thi: {elapsed_time:.2f} giây\")")
    
    # Specific input actions based on test data
    clean_test_data = test_data.replace('"', '\\"').replace("'", "\\'")
    if "Câu mẫu:" in test_data or "Tên kỹ năng:" in test_data or "File:" in test_data or "Tin nhắn:" in test_data or test_data.strip():
        step1_actions.append(f"print(\"--- BƯỚC 1.2: Nhập dữ liệu thử nghiệm: {clean_test_data[:60]} ---\")\npyautogui.click(x=600, y=400)\ntime.sleep(0.3)\npyperclip.copy(\"\"\"{test_data}\"\"\")\npyautogui.hotkey('ctrl', 'v')\ntime.sleep(0.5)")
        step1_actions.append("print(\"--- BƯỚC 1.3: Xác nhận / Bấm nút Lưu/Thực hiện ---\")\npyautogui.click(x=1200, y=650)\ntime.sleep(1)")
    else:
        step1_actions.append("print(\"--- BƯỚC 1.2: Thực hiện thao tác chính của testcase ---\")\npyautogui.click(x=600, y=400)\ntime.sleep(1)")

    step1_code = "\n\n".join(step1_actions)

    # Keywords / checking logic for Step 2
    check_keywords = []
    if "không được" in expected.lower() or "báo lỗi" in expected.lower() or "chặn" in expected.lower() or "từ chối" in expected.lower() or "trùng" in expected.lower():
        check_keywords = ["lỗi", "bắt buộc", "trùng", "đã tồn tại", "không hợp lệ", "chặn", "vượt quá", "từ chối", "Cảnh báo"]
    elif "thành công" in expected.lower() or "lưu" in expected.lower() or "hiển thị" in expected.lower() or "gán" in expected.lower():
        check_keywords = ["thành công", "Đã cập nhật", "Đã huấn luyện", "hoàn tất", "hoạt động", "OK"]
    else:
        check_keywords = ["STT", "Intent", "Kỹ năng", "Danh sách", "Trạng thái"]

    kw_list_str = str(check_keywords)

    step2_code = f"""# ==========================================
# BƯỚC 2: KIỂM TRA KẾT QUẢ VÀ TỪ KHÓA TRÊN WEB (TỐI ĐA 3 GIÂY)
# ==========================================
print("--- BƯỚC 2: Đang kiểm tra chữ trên web... ---")
start_b2 = time.time()
target_keywords = {kw_list_str}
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
    print(f"Không tìm thấy từ khóa kỳ vọng nào trong danh sách: {{target_keywords}} trên trang web.")
    print("fail")
    print("Dừng chương trình do Bước 2 không đạt yêu cầu!")
    sys.exit() # Ngắt chương trình tại đây"""

    full_code = f"""import os
import sys
import time
import pyautogui
import keyboard
import pyperclip
from PIL import ImageGrab

{comment_header}
# 1. Tạo thư mục 'autotested' nếu chưa tồn tại
output_dir = "autotested"
os.makedirs(output_dir, exist_ok=True)

def cap_man_hinh(ten_file):
    \"\"\"Hàm hỗ trợ chụp và lưu ảnh vào thư mục autotested\"\"\"
    filename = os.path.join(output_dir, ten_file)
    screenshot = ImageGrab.grab()
    screenshot.save(filename)
    print(f"-> Đã lưu ảnh: {{filename}}")

print("Bạn có 3 giây để chuyển sang trang web...")
time.sleep(3)

# ==========================================
# BƯỚC 1: {step1_desc}
# ==========================================
{perf_measure}{step1_code}

{step2_code}

# ==========================================
# BƯỚC 3: CHỤP MÀN HÌNH TỔNG THỂ ({tc_id}.png)
# ==========================================
print("--- BƯỚC 3: Tiến hành chụp màn hình hoàn thành ---")

# Lấy tên file script đang chạy và đổi đuôi .py thành .png
script_filename = sys.argv[0]
script_name_without_ext = os.path.splitext(os.path.basename(script_filename))[0]
image_name = f"{{script_name_without_ext}}.png"

cap_man_hinh(image_name)
print("Đã hoàn thành toàn bộ các bước thành công!")
"""
    return full_code

generated_count = 0
for tc in test_cases:
    tc_id = tc.get("Testcase ID", "")
    match = re.match(r"TC(\d+)", tc_id)
    if match:
        num = int(match.group(1))
        if num >= 16:
            filename = f"{tc_id}.py"
            filepath = os.path.join(output_dir, filename)
            code = generate_script_code(tc)
            with open(filepath, 'w', encoding='utf-8') as out_f:
                out_f.write(code)
            generated_count += 1

print(f"Đã sinh thành công {generated_count} file script từ TC016.py đến TC{generated_count+15}.py!")
