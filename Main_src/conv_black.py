from rembg import remove
from PIL import Image
import numpy as np
import os

# Thư mục chứa ảnh gốc (JPG)
input_folder = "./Stem/data/data_rgb"
# Thư mục lưu ảnh PNG đã xóa nền và nền đen
output_folder = "./Stem/data/data_black"
os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith(".jpg"):
        jpg_path = os.path.join(input_folder, filename)
        # Chuyển tên sang PNG
        png_filename = os.path.splitext(filename)[0] + ".png"
        output_path = os.path.join(output_folder, png_filename)

        # Mở ảnh JPG
        img = Image.open(jpg_path)

        # Xóa nền
        img_no_bg = remove(img)

        # Chuyển nền alpha=0 thành màu đen
        img_no_bg_arr = np.array(img_no_bg)
        img_no_bg_arr[img_no_bg_arr[:, :, 3] == 0] = [0, 0, 0, 255]

        # Lưu ảnh PNG kết quả
        Image.fromarray(img_no_bg_arr).save(output_path)

print("Hoàn tất: JPG → PNG, xóa nền và đổi nền thành đen!")
