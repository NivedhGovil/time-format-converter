# Usage Guide

`time-format-converter` converts 12-hour (`AM`/`PM`) time strings into 24-hour (`HH:MM` or `HH:MM:SS`) format using Python's standard library.

## Installation

Install the package from [PyPI](https://pypi.org/project/time-format-converter/): 

```
pip install time-format-converter
```

# Example Use cases: 

## Standard Cases
```python
from time_format_converter import convert_time

## Basic AM/PM conversion

print(convert_time("09:15 AM"))     # "09:15"
print(convert_time("07:45 PM"))     # "19:45"

## Midnight and noon edge cases
print(convert_time("12:00 AM"))     # "00:00"
print(convert_time("12:00 PM"))     # "12:00"

```

## Batch Conversion Example
```python
from time_format_converter import convert_time

timestamps = ["12:00 AM", "8:30 am", "12:15 PM", "11:45:00 PM"]
converted = [convert_time(t) for t in timestamps]

print(converted)
# Output: ['00:00', '08:30', '12:15', '23:45:00']

```
## Error Handling

```python
from time_format_converter import convert_time

try:
    convert_time("15:00 PM")
except ValueError:
    print(f"Invalid time format")

```