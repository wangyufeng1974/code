# 导入decimal模块
from decimal import Decimal
# 注意，这里的“0.1”和“0.2”必须是字符串
print(Decimal("0.1")+Decimal("0.2"))
print(Decimal("0.3"))

# 注意Decimal必须使用字符串表示数字