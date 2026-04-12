### _parse_qsl Function
#### Overview
The `_parse_qsl` function is used to parse a query string into a list of key-value pairs.

#### Function Signature
```python
def _parse_qsl() -> list:
    pass
```

#### Parameters
* None: This function does not take any parameters.

#### Returns
* `list`: A list of key-value pairs parsed from the query string.

#### Example Use Case
This function is typically used in web development to parse query strings from URLs.

#### Implementation Notes
The actual implementation of this function is currently missing and should be replaced with the necessary code to parse a query string. 

#### Commit Message
```markdown
Implement _parse_qsl function to parse query strings

* Create _parse_qsl function to parse query strings into key-value pairs
* Define function signature with return type
* Add example use case and implementation notes
```

#### Example Implementation
```python
from urllib.parse import parse_qsl

def _parse_qsl(query_string: str) -> list:
    """
    Parse a query string into a list of key-value pairs.
    
    Args:
    query_string (str): The query string to parse.
    
    Returns:
    list: A list of key-value pairs parsed from the query string.
    """
    return parse_qsl(query_string)

# Example usage:
query_string = "key1=value1&key2=value2"
parsed_query = _parse_qsl(query_string)
print(parsed_query)  # Output: [('key1', 'value1'), ('key2', 'value2')]
```