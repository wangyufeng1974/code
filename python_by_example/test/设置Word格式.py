from docx import Document
from docx.shared import RGBColor, Pt, Cm
import os
import glob
from docx.oxml.ns import qn

mkdir_path = r"D:/408诊改)"
if not os.path.exists(mkdir_path):
    os.mkdir(mkdir_path)

keyword = "资金"

file_path = r"D:/408/1/*.docx"
list = glob.glob(file_path)   # 搜索文件夹下所有docx文档
print(list)
# docx=Document(list[0])
# section=docx.sections[0]
# section.top_margin = Cm(5)
# docx.save("d:/aa.docx")
for file in list:
    docx = Document(file)  # 打开文件
    for section in docx.sections:  # section为文档中的节,以下设置四个页边距和装订线。
        section.top_margin=Cm(2.5)
        section.left_margin=Cm(2.5)
        section.right_margin=Cm(2)
        section.bottom_margin=Cm(2)
        section.bottom_gutter=Cm(0.5)
    paragraphs = docx.paragraphs
    for para in paragraphs:
         for run in para.runs:
            print(run.text)
            if run.text=="教师个人" or run.text=="自我诊改报告" or run.text=="2021年":
                r = run._element.rPr.rFonts      # 设置像黑体这样的中文字体，必须添加下面 2 行代码
                r.set(qn("w:eastAsia"), "黑体")
                run.font.name = "黑体"
                run.font.size = Pt(36)
            if  run.text=="二、" or run.text=="教师个人自我诊断"    \
                    or run.text=="三、" or run.text=="教师个人改进计划" \
                or run.text=="四、" or run.text=="教师个人诊改总结":
                run.font.size = Pt(16)
    #
    #
    #
    #
    # docx.save(file)


    # for paragraph in docx.paragraphs:
    #     for run in paragraph.runs:
    #         if keyword in run.text:
    #             run.font.bold = True
    #             run.font.color.rgb = RGBColor(255, 0, 0)
    #
    # docx.save(mkdir_path + "/" + os.path.basename(file))
