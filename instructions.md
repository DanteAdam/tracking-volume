# ROLE
Act as a Senior Software Architect and Python Expert specializing in Fintech/Trading Desktop Applications.

# GOAL
Build a high-performance, local-first Desktop Application using Python that connects to MetaTrader 5 (MT5) to analyze trading history.
The end-user is a high-profile investor (like Warren Buffet), so the app must be extremely stable, crash-proof, user-friendly, and accurate.

# TECHNICAL STACK & CONSTRAINTS
1.  **Language:** Python 3.10+
2.  **GUI Framework:** CustomTkinter (for a modern, professional look).
3.  **Core Library:** `MetaTrader5` (official library) for IPC.
4.  **Data Processing:** `Pandas` for vectorised calculations.
5.  **Packaging:** Must be buildable with `PyInstaller` into a single `.exe` file.
6.  **Architecture:** Strict MVC (Model-View-Controller) pattern to separate logic from UI.
7.  **Concurrency:** All blocking operations (MT5 connection, data fetching) MUST run on background threads to keep the UI responsive (No "Not Responding" allowed).

# KEY FEATURES
1.  **Multi-Broker Support:**
    *   The user must be able to select the specific `terminal64.exe` path (via File Dialog) because they install MT5 on different drives (D:, E:, etc.).
    *   The app must persist this path in a local `config.json` so the user doesn't have to re-select it next time.
2.  **History Analysis:**
    *   Fetch trading history (Deals) based on a date range (Start Date - End Date).
    *   **Logic:** Calculate "Total Lots" traded. Filter only actual trade entries (Entry IN), excluding balance operations (Deposit/Withdrawal).
3.  **Error Handling:**
    *   Graceful handling of connection failures (e.g., MT5 not running, wrong path).
    *   Show user-friendly Error Popups, never crash silently or show raw tracebacks.
4.  **Logging:**
    *   Implement a rolling file logger (`app.log`) to track steps: Connection -> Fetch -> Calculation -> Result.

# CODE STRUCTURE REQUIREMENTS
Please generate the code following this structure (simulate multiple files):

1.  `core/mt5_service.py`: Class `MT5Service` responsible for low-level MT5 interactions (initialize with path, get deals, shutdown). Use Type Hinting.
2.  `core/calculator.py`: Class responsible for Pandas logic (calculating lots, profit). Pure logic, no UI code.
3.  `utils/config_manager.py`: Class to Load/Save user settings (JSON).
4.  `ui/view_model.py` (or Controller): Handles threading and business logic orchestration.
5.  `ui/main_window.py`: The CustomTkinter UI layout.
6.  `main.py`: Entry point.

# SPECIFIC INSTRUCTIONS
-   Use `threading` for the "Calculate" button action to prevent UI freezing.
-   Ensure the `mt5.initialize(path=...)` is used correctly.
-   Add comments explaining the "Why" behind complex logic.
-   Include a `requirements.txt` content.
-   Include a command to build the `.exe` using PyInstaller.
-   Do not write comment in code.

# TONE
Professional, Production-ready, Clean Code (PEP 8).