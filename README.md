# Time-format-converter

A lightweight Python utility to convert 12-hour (AM/PM) time ranges into 24-hour format.

**Author:** Nivedh Govil  
- GitHub: [https://github.com/NivedhGovil](https://github.com/NivedhGovil)  
- Portfolio: [https://nivedhgovil.vercel.app/](https://nivedhgovil.vercel.app/)

## Features

- **Time Range Conversion:** Converts full 12-hour time spans (e.g., `9:00 AM to 5:00 PM`) directly into 24-hour ranges (`09:00 to 17:00`).
- **Accurate Edge-Case Handling:** Properly converts `12:00 AM` to `00:00` (midnight) and `12:00 PM` to `12:00` (noon).
- **Flexible Minute Omission:** Supports both `H:MM AM/PM` and shorthand `H AM/PM` formats (e.g., `9 AM to 5 PM` → `09:00 to 17:00`).
- **Strict Validation:** Raises a `ValueError` for invalid hours, out-of-range minutes, malformed spacing, or lowercase meridiem indicators.
- **Zero Dependencies:** Built exclusively using Python's standard `re` module.

## Installation

Install the package from [PyPI](https://pypi.org/project/time-format-converter/):

```bash
pip install time-format-converter 
```

## Documentation
For additional details, visit the [docs directory](https://github.com/NivedhGovil/time-format-converter/tree/main/docs)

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


## 📄 License

This project is licensed under the MIT License. 

