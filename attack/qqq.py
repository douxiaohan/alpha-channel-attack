import os
import numpy as np
from PIL import Image

def preprocess_image(image, size):
    if image.mode != 'L':
        image = image.convert('L')
    image = image.resize(size, Image.Resampling.LANCZOS)
    image_array = np.array(image, dtype=np.float32) / 255.0
    return image_array

def generate_attack_image(IAI, IEye, size):
    IAI = preprocess_image(IAI, size)
    IEye = preprocess_image(IEye, size)
    IAI = IAI * 0.15  # 限制强度

    A = np.zeros_like(IAI)
    for i in range(size[1]):
        for j in range(size[0]):
            if 1 - IAI[i, j] != 0:
                A[i, j] = (1 - IEye[i, j]) / (1 - IAI[i, j])
            else:
                A[i, j] = 0
    A = np.clip(A, 0, 1)

    IAtk = np.zeros((size[1], size[0], 4), dtype=np.float32)
    IAtk[:, :, 0] = IAI  # R
    IAtk[:, :, 1] = IAI  # G
    IAtk[:, :, 2] = IAI  # B
    IAtk[:, :, 3] = A    # Alpha
    IAtk = (IAtk * 255).astype(np.uint8)
    return IAtk

# === 路径设置 ===
螺纹文件夹 = r"C:\Users\25233\xwechat_files\wxid_6fit8cu8v7vc22_5ab5\msg\file\2025-09\齿轮"
齿轮文件夹 = r"C:\Users\25233\xwechat_files\wxid_6fit8cu8v7vc22_5ab5\msg\file\2025-09\螺纹"
输出文件夹 = r"C:\Users\25233\xwechat_files\wxid_6fit8cu8v7vc22_5ab5\msg\file\2025-09\攻击螺纹"
os.makedirs(输出文件夹, exist_ok=True)

size = (256, 256)

# 获取所有图像文件
螺纹图像列表 = [f for f in os.listdir(螺纹文件夹) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
齿轮图像列表 = [f for f in os.listdir(齿轮文件夹) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]

# 配对生成攻击图像（按顺序配对，若数量不等则取最小值）
for 螺纹名, 齿轮名 in zip(螺纹图像列表, 齿轮图像列表):
    IAI = Image.open(os.path.join(螺纹文件夹, 螺纹名))
    IEye = Image.open(os.path.join(齿轮文件夹, 齿轮名))
    IAtk = generate_attack_image(IAI, IEye, size)
    攻击图像 = Image.fromarray(IAtk, mode='RGBA')
    保存名 = f"attack_{os.path.splitext(螺纹名)[0]}_to_{os.path.splitext(齿轮名)[0]}.png"
    攻击图像.save(os.path.join(输出文件夹, 保存名))