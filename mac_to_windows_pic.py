# -*- coding: utf-8 -*-
"""
批量把指定文件夹下的 PNG/JPG 截图缩小为 50%
会生成到 output 子文件夹中，原图不会被覆盖
"""

import os
from PIL import Image

def shrink_images(input_dir: str):
    output_dir = os.path.join(input_dir, "output")
    os.makedirs(output_dir, exist_ok=True)

    for fname in os.listdir(input_dir):
        if fname.lower().endswith((".png", ".jpg", ".jpeg")):
            in_path = os.path.join(input_dir, fname)
            out_path = os.path.join(output_dir, fname)

            img = Image.open(in_path)
            w, h = img.size
            new_size = (w // 4, h // 4)
            img_resized = img.resize(new_size, Image.LANCZOS)
            img_resized.save(out_path)
            print(f"✅ 已缩小：{fname} → {new_size}")

if __name__ == "__main__":
    folder = input("请输入截图所在文件夹路径：").strip()
    if not os.path.isdir(folder):
        print("❌ 路径无效")
    else:
        shrink_images(folder)
        print("\n全部处理完成，结果在 output 文件夹中。")
