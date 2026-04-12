### `__setattr__` Method
#### Description
The `__setattr__` method in Python is a special method that is automatically called when an attribute of an object is set. It is used to customize the behavior of attribute assignment.

#### Syntax
```python
def __setattr__(self, name, value):
    pass
```

#### Parameters
* `self`: A reference to the current instance of the class.
* `name`: The name of the attribute being set.
* `value`: The value being assigned to the attribute.

#### Notes
* This method should be implemented in a class to override the default behavior of attribute assignment.
* It is typically used to perform validation, logging, or other custom actions when an attribute is set.
* The `__setattr__` method should call the `object.__setattr__` method to actually set the attribute, otherwise the attribute will not be created.

#### Example Use Case
```python
class MyClass:
    def __setattr__(self, name, value):
        if name == "my_attribute":
            # Perform some validation or action
            if value > 10:
                print("Value is too large")
            else:
                # Actually set the attribute
                object.__setattr__(self, name, value)
        else:
            # For other attributes, use the default behavior
            object.__setattr__(self, name, value)

# Usage
obj = MyClass()
obj.my_attribute = 5  # No message printed
obj.my_attribute = 15  # Prints "Value is too large"
```