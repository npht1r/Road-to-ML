from rembg import remove
from PIL import Image

input = Image.open(r"D:\Code\Python\ROAD_TO_KINGPYTHON\Libary\remove_background\pic1.jpg").convert("RGB")

output = remove(input)

output.save(r"D:\Code\Python\ROAD_TO_KINGPYTHON\Libary\remove_background\pic1_edit.png")