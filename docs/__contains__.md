### `__contains__` Method
#### Overview
The `__contains__` method is a special method in Python classes that allows objects to define their behavior when used with the `in` operator.

#### Syntax
```python
def __contains__(self, item):
    pass
```

#### Parameters
* `self`: A reference to the current instance of the class.
* `item`: The item to check for presence in the object.

#### Description
This method should return `True` if the `item` is found in the object, and `False` otherwise. It is typically used to implement membership testing for custom container classes.

#### Example Use Case
```python
class CustomList:
    def __init__(self, items):
        self.items = items

    def __contains__(self, item):
        return item in self.items

my_list = CustomList([1, 2, 3])
print(2 in my_list)  # Output: True
print(4 in my_list)  # Output: False
```

#### Notes
* The `__contains__` method is called when the `in` operator is used on an instance of the class.
* The method should be implemented to handle the specific membership testing logic for the class.
* If the method is not implemented, the `in` operator will raise a `TypeError`.