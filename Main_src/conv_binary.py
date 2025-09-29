# from PIL import Image
# import numpy as np
# import os

# # Thư mục chứa ảnh nền đen
# input_folder = "./Stem/data/data_black"
# # Thư mục lưu ảnh binary
# output_folder = "./Stem/data/data_bina"
# os.makedirs(output_folder, exist_ok=True)

# for filename in os.listdir(input_folder):
#     if filename.lower().endswith((".jpg", ".png", ".jpeg")):
#         input_path = os.path.join(input_folder, filename)
#         output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".png")
        
#         # Mở ảnh
#         img = Image.open(input_path).convert("L")  # chuyển sang grayscale
        
#         # Chuyển sang numpy array
#         img_arr = np.array(img)
        
#         # Chuyển thành binary: pixel > 0 → 255, pixel = 0 → 0
#         img_binary_arr = np.where(img_arr > 0, 255, 0).astype(np.uint8)
        
#         # Tạo ảnh PIL từ mảng
#         img_binary = Image.fromarray(img_binary_arr)
        
#         # Lưu ảnh binary
#         img_binary.save(output_path)

# print("Hoàn tất chuyển ảnh nền đen sang binary!")


# from PIL import Image
# import numpy as np
# import os

# # Thư mục chứa ảnh grayscale
# input_folder = "./Stem/data/data_grey"
# # Thư mục lưu ảnh binary
# output_folder = "./Stem/data/data_bina"
# os.makedirs(output_folder, exist_ok=True)

# # Ngưỡng chuyển grayscale → binary
# threshold = 50  # pixel > threshold sẽ thành object trắng

# for filename in os.listdir(input_folder):
#     if filename.lower().endswith((".jpg", ".png", ".jpeg")):
#         input_path = os.path.join(input_folder, filename)
#         output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".png")
        
#         # Mở ảnh grayscale
#         img = Image.open(input_path).convert("L")
#         img_arr = np.array(img)
        
#         # Chuyển sang binary: pixel > threshold → trắng, ngược lại → đen
#         img_binary_arr = np.where(img_arr > threshold, 255, 0).astype(np.uint8)
        
#         # Lưu ảnh binary
#         Image.fromarray(img_binary_arr).save(output_path)

# print("Hoàn tất chuyển grayscale → binary!")


# import cv2
# import os

# input_folder = "./Stem/data/data_rgb"
# output_folder = "./Stem/data/data_bina"
# os.makedirs(output_folder, exist_ok=True)

# for filename in os.listdir(input_folder):
#     if filename.lower().endswith((".jpg", ".png", ".jpeg")):
#         input_path = os.path.join(input_folder, filename)
#         output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".png")
        
#         # Đọc ảnh RGB
#         img = cv2.imread(input_path)
        
#         # Chuyển sang grayscale
#         gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
#         # Chuyển sang binary, đảo ngược: vật thể trắng, nền đen
#         _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        
#         # Lưu ảnh binary
#         cv2.imwrite(output_path, binary)

# print("Hoàn tất: RGB → Binary (object trắng – nền đen)!")

from PIL import Image
import numpy as np
import os

input_folder = "./Stem/data/data_white"   # thư mục chứa ảnh nền trắng
output_folder = "./Stem/data/data_bina"    # thư mục lưu ảnh binary
os.makedirs(output_folder, exist_ok=True)

# Ngưỡng để phân biệt object và nền
threshold = 240  # pixel > threshold → xem là nền trắng

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".jpg", ".png", ".jpeg")):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".png")
        
        # Mở ảnh và chuyển sang grayscale
        img = Image.open(input_path).convert("L")
        img_arr = np.array(img)
        
        # Chuyển sang binary: object trắng, nền đen
        binary_arr = np.where(img_arr > threshold, 0, 255).astype(np.uint8)
        
        # Lưu ảnh binary
        Image.fromarray(binary_arr).save(output_path)

print("Hoàn tất chuyển nền trắng → binary (object trắng – nền đen)!")
