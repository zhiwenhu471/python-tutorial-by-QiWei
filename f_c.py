def convertfc(f=None, c=None):
    if f is not None and c is not None:
        return None
    if f is not None:
        return round((f - 32) * 5 / 9, 2)
    if c is not None:
        return round(c * 9 / 5 + 32, 2)
    return None

temp = input("输入温度（格式如 f=32 或 c=32）:").lower().replace(" ", "")
"""获取输入数据，统一小写，删除空格。"""

try:
    u, n = temp.split("=")
    n = int(n)
except (ValueError, IndexError):
    print("输入格式错误！请按 f=32 或 c=32 格式输入")
    exit()

if u not in ["f", "c"]:
    print("单位错误！仅支持 f（华氏度）或 c（摄氏度）")
    exit()

result = convertfc(**{u: n}) # ** 是对字典解包
if result is None:
    print("转换失败，请检查参数")
else:
    print(f"转换结果：{result}")