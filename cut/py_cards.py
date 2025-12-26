import os

# 设置你的 cards 文件夹路径
folder_path = r"C:\Users\XTANG\Desktop\tempera\e_game\cut\cards"

# 获取所有文件，过滤图片
file_list = [f for f in os.listdir(folder_path) if f.lower().endswith(('.jpg', '.png'))]

# 构建 JS 数组字符串
js_array = "const allCards = [" + ", ".join(f"'{f}'" for f in file_list) + "];"

# 输出到控制台
print(js_array)

# 输出到文件
output_file = os.path.join(folder_path, "cards_array.txt")
with open(output_file, "w", encoding="utf-8") as f:
    f.write(js_array)

# 正确打印路径
print(f"\n已生成 cards_array.txt 文件，路径：{output_file}")

