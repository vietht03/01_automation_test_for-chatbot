import pyautogui
import time

# ==============================================================================
# HƯỚNG DẪN CÀI ĐẶT VÀ CHẠY:
# 1. Cài đặt thư viện (nếu chưa có):
#    pip install pyautogui
#
# 2. Chạy file script:
#    python auto_click.py
#
# TÍNH NĂNG AN TOÀN (FAILSAFE):
# PyAutoGUI mặc định bật FailSafe. Trong trường hợp cần dừng khẩn cấp,
# hãy di chuyển nhanh con trỏ chuột về vị trí góc trên-trái màn hình (tọa độ 0,0).
# ==============================================================================

def main():
    # Bật tính năng an toàn FailSafe (di chuột về góc (0,0) để dừng chương trình)
    pyautogui.FAILSAFE = True

    # Khoảng thời gian tạm dừng mặc định sau mỗi thao tác (giây)
    pyautogui.PAUSE = 0.5

    # Lấy độ phân giải màn hình hiện tại
    screen_width, screen_height = pyautogui.size()
    print(f"[+] Kích thước màn hình: {screen_width} x {screen_height}")

    target_x = 1857
    target_y = 883

    # Kiểm tra xem tọa độ có vượt quá màn hình không
    if target_x >= screen_width or target_y >= screen_height:
        print(f"[!] Cảnh báo: Tọa độ ({target_x}, {target_y}) nằm ngoài phạm vi màn hình ({screen_width}x{screen_height}).")
        print("    Vui lòng kiểm tra lại độ phân giải màn hình của bạn.")

    # Đếm ngược 3 giây trước khi click để chuẩn bị (chuyển tab/cửa sổ nếu cần)
    print("\n[+] Chuẩn bị click sau 3 giây... (Đã sẵn sàng)")
    for i in range(2, 0, -1):
        print(f"    {i}...")
        time.sleep(1)

    # Thực hiện click chuột trái tại vị trí chỉ định
    print(f"[+] Đang thực hiện nhấp chuột tại X={target_x}, Y={target_y}")
    pyautogui.click(x=target_x, y=target_y)
    
    print("[+] Hoàn tất!")

if __name__ == "__main__":
    main()