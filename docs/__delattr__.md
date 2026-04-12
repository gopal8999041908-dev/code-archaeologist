### `__delattr__` Method
#### Description
The `__delattr__` method in Python is a special method that is automatically called when an attribute of an object is deleted using the `del` statement.

#### Syntax
```python
def __delattr__(self, name):
    # Method implementation
```

#### Parameters
* `self`: A reference to the current instance of the class.
* `name`: The name of the attribute to be deleted.

#### Example Use Case
```python
class ExampleClass:
    def __init__(self):
        self.attribute = "Example Value"

    def __delattr__(self, name):
        print(f"Deleting attribute: {name}")
        super().__delattr__(name)

obj = ExampleClass()
print(obj.attribute)  # Prints: Example Value
del obj.attribute  # Deletes the attribute and calls __delattr__
```

#### Notes
* The `__delattr__` method is used to customize the behavior when an attribute is deleted from an object.
* If the attribute does not exist, an `AttributeError` is raised.
* The `super().__delattr__(name)` call is used to ensure the attribute is actually deleted from the object.
* This method should be implemented in conjunction with the `__setattr__` and `__getattr__` methods to provide a comprehensive attribute management system.