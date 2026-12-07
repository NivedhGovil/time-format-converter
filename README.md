# Time-format-converter
A lightweight utility to convert 12-hour (AM/PM) time strings into 24-hour format.

**Author** : Nivedh Govil  <br> 
@https://github.com/NivedhGovil <br>  
@https://nivedhgovil.vercel.app/ <br> 
## Features

- **Accurate Edge-Case Handling:** Properly converts `12:00 AM` to `00:00` (midnight) and `12:00 PM` to `12:00` (noon).
- **Flexible Input Parsing:** Handles single-digit hours (`9:30 AM`), lowercase meridiem indicators (`am`/`pm`), and optional spacing (`02:30PM`).
- **Seconds Support:** Works seamlessly with both `HH:MM` and `HH:MM:SS` formats.
- **Zero Dependencies:** Written using standard library features only.

## Usage

Run 
```
pip install time-format-converter
``` 
in your terminal 


## Documentation

Go to https://pypi.org/project/time-format-converter/


## Example 

```python
from time_format_converter import convert_time


print(convert_time("12:00 AM"))     # Output: "00:00"
print(convert_time("09:15 am"))     # Output: "09:15"
print(convert_time("12:30 PM"))     # Output: "12:30"
print(convert_time("07:45:10 PM"))  # Output: "19:45:10" 

```

## 📄 License

This project is licensed under the MIT License. 

