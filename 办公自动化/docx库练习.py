from docx import Document
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT  # 导入对齐方式
from docx.shared import Pt,Inches  # 导入磅，英寸 单位
# from docx.shared import Inches
doc=Document()  # 新建并打开一个空白文档
para=doc.add_paragraph("欢迎光临！")    # add_paragraph添加一个段落
heading=doc.add_heading("一级标题",level=1)   # add_heading添加一个一级标题，level从1到9的整数
para_1=para.insert_paragraph_before("Hello!")  # insert_paragraph_before 在para段落前插入一个段落

run=para.add_run("测试docx库的使用。")  #在段尾添加文字 add_run
run.bold=True # 设置添加的文字加粗
para_format=para.paragraph_format   # paragraph_format段落格式
para_format.alignment=WD_PARAGRAPH_ALIGNMENT.CENTER  # WD_PARAGRAPH_ALIGNMENT.CENTER居中
para_format.left_indent=Pt(125)     # 左缩进
para_format.right_indent=Pt(100)    # 右缩进
para_format.first_line_indent=Pt(33) # 首行缩进
para_format.space_before=Pt(30)  # 段前间距
para_format.space_after=Pt(30)  # 段后间距


doc.add_page_break()  # add_page_break 插入一个硬分页符

# table=doc.add_table(rows=2,cols=2)   # add_table 插入一个2行，2列的表格
# for row in table.rows:   # 表格行 table.rows 表格列 table.cols
#     for cell in row.cells:  # row.cells 单元格
#         print(cell.text)   # cell.text单元格文本内容

doc.save("d:/11.docx")
