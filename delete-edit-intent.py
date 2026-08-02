import pyautogui
import time
import keyboard  # Thư viện để bắt sự kiện phím Esc toàn cục

# ==============================================================================
# HƯỚNG DẪN CÀI ĐẶT VÀ CHẠY:
# 1. Cài đặt thư viện (thêm thư viện keyboard):
#    pip install pyautogui keyboard
#
# 2. Chạy file script:
#    python auto_click.py
#
# TÍNH NĂNG AN TOÀN:
# - Nhấn phím ESC bất kỳ lúc nào để DỪNG DỪNG VÒNG LẶP ngay lập tức.
# - Hoặc di chuyển nhanh con trỏ chuột về góc trên-trái (0,0) để dùng FailSafe.
# ==============================================================================

def sleep_with_esc_check(seconds):
    """
    Chia nhỏ thời gian chờ thành các khoảng ngắn (0.02s) 
    để bắt phím ESC ngay lập tức mà không cần đợi hết khoảng nghỉ.
    """
    step = 0.02
    elapsed = 0.0
    while elapsed < seconds:
        if keyboard.is_pressed('esc'):
            return True  # Nhấn ESC -> Trả về True
        time.sleep(step)
        elapsed += step
    return False

def main():
    # Bật tính năng an toàn FailSafe (di chuột về góc 0,0)
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0.05

    # Lấy độ phân giải màn hình hiện tại
    screen_width, screen_height = pyautogui.size()
    print(f"[+] Kích thước màn hình: {screen_width} x {screen_height}")

    target_x = 1857
    target_y = 583

    # Kiểm tra xem tọa độ có vượt quá màn hình không
    if target_x >= screen_width or target_y >= screen_height:
        print(f"[!] Cảnh báo: Tọa độ ({target_x}, {target_y}) nằm ngoài phạm vi màn hình ({screen_width}x{screen_height}).")
        print("    Vui lòng kiểm tra lại độ phân giải màn hình của bạn.")

    # Đếm ngược 3 giây trước khi bắt đầu
    print("\n[+] Chuẩn bị bắt đầu sau 3 giây... (Chuyển sang tab/cửa sổ cần click)")
    for i in range(3, 0, -1):
        if keyboard.is_pressed('esc'):
            print("\n[!] Đã hủy chương trình trước khi bắt đầu!")
            return
        print(f"    {i}...")
        time.sleep(1)

    total_clicks = 300
    delay_seconds = 0.45

    print(f"\n[+] Bắt đầu thực hiện {total_clicks} lần click (khoảng cách {delay_seconds}s/lần)...")
    print("[!] Ghi chú: BẤM PHÍM 'ESC' HOẶC DI CHUỘT VỀ GÓC (0,0) ĐỂ DỪNG LẬP TỨC.\n")

    try:
        stopped_by_esc = False

        for i in range(1, total_clicks + 1):
            # Kiểm tra bấm Esc trước khi click
            if keyboard.is_pressed('esc'):
                stopped_by_esc = True
                break

            pyautogui.click(x=target_x, y=target_y)
            print(f"[+] Lần {i}/{total_clicks}: Đã nhấp tại X={target_x}, Y={target_y}")

            # Nghỉ 0.6s, nếu phát hiện nhấn Esc trong lúc chờ thì ngắt luôn
            if sleep_with_esc_check(delay_seconds):
                stopped_by_esc = True
                break

        if stopped_by_esc:
            print("\n[!] Đã nhận lệnh ngắt từ phím ESC. Đã dừng vòng lặp thành công!")
        else:
            print("\n[+] Hoàn tất đủ 300 lần click!")

    except pyautogui.FailSafeException:
        print("\n[!] Kích hoạt FailSafe: Đã ngắt chương trình khẩn cấp bằng thao tác di chuột!")

if __name__ == "__main__":
    main()