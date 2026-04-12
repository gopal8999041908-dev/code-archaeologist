### `__repr__` Method
#### Purpose
The `__repr__` method is a special method in Python classes that returns a string representation of the object, which is useful for debugging.

#### Syntax
```python
def __repr__(self) -> str:
    """
    Returns a string representation of the object.
    
    :return: A string representation of the object.
    """
    pass
```

#### Parameters
* `self`: A reference to the instance of the class.

#### Return Value
* A string representation of the object.

#### Example Use Case
```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Person(name='{self.name}', age={self.age})"

person = Person("John Doe", 30)
print(person)  # Output: Person(name='John Doe', age=30)
```

#### Best Practices
* The `__repr__` method should return a string that is a valid Python expression, if possible.
* The string should be as informative as possible, including the class name and relevant attributes.
* The `__repr__` method should not raise any exceptions.