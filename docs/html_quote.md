### HTML Quote Function
#### Overview

The `html_quote` function is designed to replace special characters in a string with their corresponding HTML entities. This is useful for preventing cross-site scripting (XSS) attacks and ensuring that user-input data is properly sanitized.

#### Function Definition

```python
def html_quote(input_string: str) -> str:
    """
    Replace special characters in a string with their corresponding HTML entities.

    Args:
    input_string (str): The string to be sanitized.

    Returns:
    str: The sanitized string with special characters replaced.
    """
    # Implementation of the function goes here
    pass
```

#### Usage

To use the `html_quote` function, simply call it with a string argument:

```python
sanitized_string = html_quote("<script>alert('XSS')</script>")
print(sanitized_string)
```

#### Notes

* The function takes a single string argument `input_string`.
* The function returns a string with special characters replaced.
* The implementation of the function is currently a placeholder and should be replaced with the actual logic for replacing special characters.

### Future Development

To complete the implementation of the `html_quote` function, you can use Python's built-in `html.escape()` function, which replaces special characters with their corresponding HTML entities. Here's an example implementation:

```python
import html

def html_quote(input_string: str) -> str:
    """
    Replace special characters in a string with their corresponding HTML entities.

    Args:
    input_string (str): The string to be sanitized.

    Returns:
    str: The sanitized string with special characters replaced.
    """
    return html.escape(input_string)
```