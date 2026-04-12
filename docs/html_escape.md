### HTML Escape Function
#### Description
The `html_escape` function is designed to escape special characters in a given string to prevent HTML injection and ensure safe rendering of HTML content.

#### Function Signature
```python
def html_escape() -> str:
    pass
```

#### Parameters
* None (currently not implemented)

#### Returns
* `str`: The escaped HTML string (currently not implemented)

#### Example Use Case
This function can be used in web development to prevent cross-site scripting (XSS) attacks by escaping user input before rendering it as HTML.

#### Future Implementation
The `html_escape` function will be implemented using Python's built-in `html.escape()` function or a similar library. 

### Example Implementation
```python
import html

def html_escape(input_string: str) -> str:
    """
    Escapes special characters in a given string to prevent HTML injection.

    Args:
        input_string (str): The string to be escaped.

    Returns:
        str: The escaped HTML string.
    """
    return html.escape(input_string)

# Example usage
user_input = "<script>alert('XSS')</script>"
escaped_input = html_escape(user_input)
print(escaped_input)
```

#### Notes
* This function is currently not implemented and should be completed with proper escaping logic.
* The `input_string` parameter and return type should be updated according to the implementation details.