import os
import sys
from docx import Document
# print(os.name)  输出操作系统名称
# print(sys.platform) 输出运行平台
file_dir = "d:/408/1"
file_lists=os.listdir(file_dir)
print(file_lists)
for file in file_lists:
    doc=Document(file_dir+"/"+file)


