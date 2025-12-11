# python
class MyClass:
    def __init__(self):
        self._protected = "convention: protected"
        self.__private = "name-mangled private"

    def get_private(self):           # recommended: public accessor
        return self.__private

    def __private_method(self):      # private method (name-mangled)
        return "called private method"

obj = MyClass()

# recommended: use public accessor
print("via getter:", obj.get_private())

# direct access using name-mangled attribute
print("direct mangled:", obj._MyClass__private)

# using getattr with mangled name
print("getattr mangled:", getattr(obj, "_MyClass__private"))

# calling a private method via mangled name
print("call private method:", obj._MyClass__private_method())

# single underscore attribute (convention only)
print("protected attr:", obj._protected)
