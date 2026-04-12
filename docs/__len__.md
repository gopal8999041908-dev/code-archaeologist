### `__len__` Method
#### Description
The `__len__` method in Python is a special method that returns the number of items in an object. It is typically used in classes to define the length of a custom object.

#### Syntax
```python
def __len__(self):
    pass
```

#### Parameters
* `self`: A reference to the current instance of the class.

#### Return Value
The `__len__` method should return an integer representing the number of items in the object.

#### Example Use Case
```python
class CustomList:
    def __init__(self, elements):
        self.elements = elements

    def __len__(self):
        return len(self.elements)

my_list = CustomList([1, 2, 3, 4, 5])
print(len(my_list))  # Output: 5
```

#### Notes
* The `__len__` method is called when the built-in `len()` function is used on an object.
* This method should be implemented in classes that want to support the `len()` function.
* The return value of this method should be a non-negative integer.