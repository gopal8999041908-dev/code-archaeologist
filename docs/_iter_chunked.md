### _iter_chunked Function
#### Purpose
The `_iter_chunked` function is used to iterate over data in chunks.

#### Syntax
```python
def _iter_chunked():
    pass
```

#### Parameters
* None

#### Returns
* None (currently not implemented)

#### Notes
* This function is currently not implemented and does not return or accept any parameters.
* The purpose of this function is likely to split large datasets into smaller, more manageable chunks for processing or iteration.

#### Example Use Case
Once implemented, this function could be used to process large files or datasets by breaking them down into smaller chunks:
```python
# Assuming _iter_chunked is implemented to take an iterable and chunk size
for chunk in _iter_chunked(my_data, chunk_size=100):
    # Process the chunk
    process_data(chunk)
```

#### Implementation
To implement this function, you would need to define the parameters it accepts (e.g., an iterable and a chunk size) and the logic to split the data into chunks. Example implementation:
```python
def _iter_chunked(iterable, chunk_size):
    """
    Iterate over an iterable in chunks.

    Args:
        iterable: The iterable to chunk.
        chunk_size: The size of each chunk.

    Yields:
        A chunk of the iterable.
    """
    it = iter(iterable)
    while True:
        chunk = tuple(islice(it, chunk_size))
        if not chunk:
            return
        yield chunk
```