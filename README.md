# Weather Project (Python)

This is a weather speaker in Python. It fetches the current temperature for a city using WeatherAPI and speaks the result using Windows SAPI (Text-to-Speech).

Author: kartik

## Features

- Query current temperature for any city
- Prints temperature in °C to the console
- Speaks the temperature using Windows SAPI (requires Windows)

## Prerequisites

- Python 3.7 or newer
- Windows (for the SAPI voice feature)
- Internet connection
- A WeatherAPI API key (get one at https://www.weatherapi.com/)

## Installation

1. (Optional) Create a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install requests pywin32
   ```

## Usage

1. Run the script from the project directory:

   ```powershell
   python weather.py
   ```

2. When prompted, type a city name (for example: `London`) and press Enter.
3. Type `exit` and press Enter to quit.

Example session:

```
Enter the city (or type 'exit' to quit): London
Temperature: 14 °C
```

The script will also speak: "Current temperature in London is 14 degree Celsius" (Windows only).

## Configuration & Security

- The script currently contains a WeatherAPI key directly in `weather.py`. For security, avoid committing API keys to version control.
- Recommendations:
  - Replace the hard-coded key with an environment variable and update the script to read it from `os.environ`.
  - Or store the key in a separate, ignored configuration file.

## Troubleshooting

- If you see errors about `win32com` or `pywin32`, ensure `pywin32` is installed and you are on Windows.
- If the API request fails, confirm your API key is valid and you have network access.

## License

No license specified. Add a `LICENSE` file if you want to designate one.

## Contact

If you want help improving this script or making it cross-platform, open an issue or reach out.
