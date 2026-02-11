# Trading Volume Calculator

A high-performance, local-first desktop application built with Python that connects to MetaTrader 5 (MT5) to analyze trading history and calculate total trading volume in lots.

## Features

- **Multi-Broker Support**: Select specific MT5 terminal path via file dialog, with persistent configuration.
- **History Analysis**: Fetch and analyze trading deals within a specified date range.
- **Accurate Calculations**: Calculate total lots traded, filtering only actual trade entries (excluding balance operations).
- **User-Friendly GUI**: Modern interface using CustomTkinter.
- **Error Handling**: Graceful handling of connection failures with user-friendly error messages.
- **Logging**: Rolling file logger for tracking application steps.
- **Responsive UI**: Background threading prevents UI freezing during calculations.

## Requirements

- Python 3.10+
- MetaTrader 5 terminal installed
- Windows/Linux/Mac (compatible with MT5)

## Installation

1. Clone or download this repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Ensure MetaTrader 5 is installed and running on your system.

## Usage

1. Run the application:
   ```bash
   python main.py
   ```

2. Select the MT5 terminal path using the "Browse" button (usually `terminal64.exe`).

3. Enter the start and end dates in YYYY-MM-DD format.

4. Click "Calculate Total Lots" to fetch and analyze the trading history.

5. View the result in the popup message.

## Building Executable

To build a standalone executable using PyInstaller:

```bash
pyinstaller --onefile --windowed main.py
```

This will create a single `.exe` file in the `dist/` directory.

## Architecture

The application follows a strict MVC (Model-View-Controller) pattern:

- **Model**: `core/` - MT5 service and calculator logic
- **View**: `ui/` - CustomTkinter GUI components
- **Controller**: `ui/view_model.py` - Business logic orchestration with threading

## Configuration

User settings (MT5 path) are stored in `config.json` in the application directory.

## Logging

Application logs are written to `app.log` with rolling file handling.

## License

MIT License