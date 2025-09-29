from PIL import Image
import os

# Thư mục chứa ảnh gốc (RGB)
input_folder = "./Stem/data/data_rgb"
# Thư mục lưu ảnh grayscale
output_folder = "./Stem/data/data_grey"
os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".jpg", ".png", ".jpeg")):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".png")
        
        # Mở ảnh RGB
        img = Image.open(input_path)
        
        # Chuyển sang grayscale
        img_grey = img.convert("L")
        
        # Lưu ảnh grayscale
        img_grey.save(output_path)

print("Hoàn tất chuyển RGB → Grayscale!")


