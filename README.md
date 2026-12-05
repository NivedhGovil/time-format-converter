# time-format-converter
A lightweight utility to convert 12-hour (AM/PM) time strings into 24-hour format.


## ✨ Features

- **Accurate Edge-Case Handling:** Properly converts `12:00 AM` to `00:00` (midnight) and `12:00 PM` to `12:00` (noon).
- **Flexible Input Parsing:** Handles single-digit hours (`9:30 AM`), lowercase meridiem indicators (`am`/`pm`), and optional spacing (`02:30PM`).
- **Seconds Support:** Works seamlessly with both `HH:MM` and `HH:MM:SS` formats.
- **Zero Dependencies:** Written using standard library features only.

## 🚀 Usage

### Example Input & Output

| 12-Hour Input | 24-Hour Output | Notes |
| :--- | :--- | :--- |
| `12:00 AM` | `00:00` | Midnight edge case |
| `09:15 am` | `09:15` | Morning with lowercase |
| `12:30 PM` | `12:30` | Noon edge case |
| `07:45:10 PM` | `19:45:10` | Includes seconds |



## 📄 License

This project is licensed under the MIT License. 

