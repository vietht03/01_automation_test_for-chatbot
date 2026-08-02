import os
import sys
import time
import subprocess
import argparse
from datetime import datetime

def parse_args():
    """Cấu hình các tham số truyền từ dòng lệnh (Command Line Options)"""
    parser = argparse.ArgumentParser(description="AntBot Test Runner (TC001 - TC123)")
    parser.add_argument("--start", type=int, default=1, help="Test case bắt đầu (VD: 1 cho TC001)")
    parser.add_argument("--end", type=int, default=123, help="Test case kết thúc (VD: 123 cho TC123)")
    parser.add_argument("--delay", type=float, default=1.0, help="Thời gian nghỉ (giây) giữa các test case")
    parser.add_argument("--report-dir", type=str, default="test_reports", help="Thư mục lưu báo cáo")
    return parser.parse_args()

def run_test_cases():
    args = parse_args()

    # Tạo thư mục báo cáo nếu chưa có
    os.makedirs(args.report_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    summary_file = os.path.join(args.report_dir, f"execution_summary_{timestamp}.txt")
    
    results = []
    total_passed = 0
    total_failed = 0
    total_skipped = 0

    print("=" * 60)
    print(f"🚀 BẮT ĐẦU CHẠY BỘ KIỂM THỬ ANTBOT (TC{args.start:03d} -> TC{args.end:03d})")
    print(f"⏰ Thời gian bắt đầu: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    # Vòng lặp thực thi từ TC_start đến TC_end
    for i in range(args.start, args.end + 1):
        tc_name = f"TC{i:03d}"
        tc_filename = f"{tc_name}.py"
        
        print(f"\n[{i}/{args.end}] Đang xử lý {tc_filename}...", end=" ", flush=True)

        # 1. Kiểm tra nếu file không tồn tại -> Tự động SKIPPED và chuyển sang file kế tiếp
        if not os.path.exists(tc_filename):
            print("⚠️ SKIPPED (File không tồn tại)")
            results.append((tc_name, "SKIPPED", 0.0, "File không tồn tại"))
            total_skipped += 1
            continue

        start_time = time.time()
        try:
            # 2. Thực thi file Python test case dưới dạng Subprocess độc lập
            proc = subprocess.run(
                [sys.executable, tc_filename],
                capture_output=True,
                text=True,
                timeout=300  # Timeout 5 phút/test case để tránh treo lặp vô tận
            )
            duration = time.time() - start_time

            if proc.returncode == 0:
                print(f"✅ PASSED ({duration:.2f}s)")
                results.append((tc_name, "PASSED", duration, ""))
                total_passed += 1
            else:
                print(f"❌ FAILED ({duration:.2f}s)")
                error_msg = proc.stderr.strip() if proc.stderr else proc.stdout.strip()
                # Lấy 2 dòng lỗi cuối cùng để tóm tắt
                short_error = "\n".join(error_msg.splitlines()[-2:]) if error_msg else "Unknown Error"
                results.append((tc_name, "FAILED", duration, short_error))
                total_failed += 1

        except subprocess.TimeoutExpired:
            duration = time.time() - start_time
            print(f"⏱️ TIMEOUT ({duration:.2f}s)")
            results.append((tc_name, "TIMEOUT", duration, "Test case vượt quá thời gian tối đa (300s)"))
            total_failed += 1
        except Exception as e:
            duration = time.time() - start_time
            print(f"💥 ERROR ({duration:.2f}s)")
            results.append((tc_name, "ERROR", duration, str(e)))
            total_failed += 1

        # Nghỉ giữa các bài test
        time.sleep(args.delay)

    # 3. Tổng kết ra Console
    print("\n" + "=" * 60)
    print("📊 TỔNG KẾT KẾT QUẢ CHẠY TEST CASE")
    print("=" * 60)
    print(f"Tổng số Test Cases    : {len(results)}")
    print(f"✅ PASSED             : {total_passed}")
    print(f"❌ FAILED/ERROR       : {total_failed}")
    print(f"⚠️ SKIPPED            : {total_skipped}")
    print("=" * 60)

    # 4. Ghi báo cáo chi tiết vào file TXT
    with open(summary_file, "w", encoding="utf-8") as f:
        f.write("BÁO CÁO KẾT QUẢ CHẠY TỰ ĐỘNG ANTBOT\n")
        f.write(f"Thời gian thực thi: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"Tổng số: {len(results)} | PASSED: {total_passed} | FAILED: {total_failed} | SKIPPED: {total_skipped}\n\n")
        f.write(f"{'Test Case':<12} | {'Trạng thái':<10} | {'Thời gian (s)':<12} | Ghi chú / Lỗi\n")
        f.write("-" * 65 + "\n")
        for tc_name, status, duration, note in results:
            note_single_line = note.replace("\n", " | ")
            f.write(f"{tc_name:<12} | {status:<10} | {duration:<12.2f} | {note_single_line}\n")

    print(f"📁 Báo cáo chi tiết đã được lưu tại: {summary_file}")

if __name__ == "__main__":
    run_test_cases()