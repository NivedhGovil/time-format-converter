# Usage Guide

`time-format-converter` converts 12-hour (`AM`/`PM`) time strings into 24-hour (`HH:MM` or `HH:MM:SS`) format using Python's standard library.

## Installation

Install the package from [PyPI](https://pypi.org/project/time-format-converter/): 

```
pip install time-format-converter
```

# Example Use cases: 

### Usage Guide

```
from time_format_converter.converter import convert

# Standard time ranges
print(convert("9:00 AM to 5:00 PM"))    # Output: "09:00 to 17:00"
print(convert("9 AM to 5 PM"))          # Output: "09:00 to 17:00"
print(convert("10:30 PM to 8:50 AM"))   # Output: "22:30 to 08:50"

# Midnight and noon edge cases
print(convert("12:00 AM to 12:00 PM"))  # Output: "00:00 to 12:00"
print(convert("12 AM to 12 PM"))
```
<br> 

### Batch Conversion
```python

from time_format_converter.converter import convert

shifts = [
    "9:00 AM to 5:00 PM",
    "12 AM to 8:30 AM",
    "12:15 PM to 11:45 PM"
]

converted = [convert(shift) for shift in shifts]
print(converted)
```

