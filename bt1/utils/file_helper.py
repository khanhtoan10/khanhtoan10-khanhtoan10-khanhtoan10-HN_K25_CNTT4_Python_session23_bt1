import os


def create_log_dir(dir_name):
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
        print(f"[INFO] Khởi tạo hệ thống lưu trữ log... Thành công.")
    else:
        print(f"[INFO] Thư mục '{dir_name}' đã tồn tại.")
