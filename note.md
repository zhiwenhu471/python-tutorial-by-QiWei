下划线 (_) 主要用于实现 Python 中的访问限制和名称修饰（Name Mangling），
以区分变量或方法是“公共的”（Public）、“受保护的”（Protected）还是
“私有的”（Private）

1. 单下划线前缀 (_var):
   - 约定俗成的表示该变量或方法是“受保护的”，
     意味着它不应该被类外部直接访问。
   - 这只是一个约定，Python 并不会强制执行访问限制。
   - 例如:
     ```python
     class MyClass:
         def __init__(self):
             self._protected_var = 42
     ```
     
2. 双下划线前缀 (__var):
   - 表示该变量或方法是“私有的”，
     Python 会对其名称进行修饰以防止外部访问。
   - 这种名称修饰会将变量名改为 _ClassName__var 的形式。
     - 例如:
```python
class MyClass:
    def __init__(self):
        self.__private_var = 99
obj = MyClass()
print(obj.__private_var)  # 会引发 AttributeError
print(obj._MyClass__private_var)  # 正确访问私有变量
```
       
3. 单下划线 (_) 作为临时变量:
   - 在某些情况下，单下划线被用作临时变量名，
     通常在循环或解包操作中表示该变量的值不重要。
   - 例如:
     ```python
     for _ in range(5):
         print("Hello")
     ```
     
