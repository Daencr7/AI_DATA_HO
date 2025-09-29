from PIL import Image
import os

input_folder = "./Stem/data/data_white"   # thư mục chứa ảnh gốc
output_folder = "./Stem/data/data_resize" # thư mục lưu ảnh resized
os.makedirs(output_folder, exist_ok=True)

target_size = (64, 128)  # (width, height)

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".jpg", ".png", ".jpeg")):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)
        
        # Mở ảnh
        img = Image.open(input_path)
        
        # Resize ảnh
        img_resized = img.resize(target_size, Image.Resampling.LANCZOS)
        
        # Lưu ảnh resized
        img_resized.save(output_path)

print("Hoàn tất resize ảnh về 64x128!")
