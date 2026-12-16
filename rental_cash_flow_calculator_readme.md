# Rental Cash-Flow Calculator

A lightweight Python tool that calculates the monthly net cash flow of a rental property by reading financial inputs directly from an Excel spreadsheet (`property_inputs.xlsx`).

## How It Works

The calculator reads three core monthly figures from `property_inputs.xlsx` and subtracts your operating expenses and debt service from your total monthly rent:

$$\text{Monthly Cash Flow} = \text{Monthly Rent} - \text{Monthly Operating Expenses} - \text{Monthly Debt Service}$$

### Spreadsheet Setup (`property_inputs.xlsx`)

Open `property_inputs.xlsx` and enter your three numbers into column **B** next to their corresponding labels in column **A**:

| Cell | Label (Column A) | Sample Input (Column B) |
| :--- | :--- | :--- |
| **B1** | Monthly rent | `2000.5` |
| **B2** | Monthly operating expenses | `500` |
| **B3** | Monthly debt service | `1100` |

> **Note:** Make sure to save and close `property_inputs.xlsx` after updating your numbers before running the script.

## Windows Setup & Usage

Follow these steps in **Command Prompt** or **PowerShell** from your project's root directory to set up your environment and run the calculator.

### 1. Create a Virtual Environment
Create an isolated Python virtual environment named `.venv`:
```cmd
python -m venv .venv
```

### 2. Install Dependencies
Install the required packages listed in `requirements.txt` directly using the virtual environment's Python executable:
```cmd
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Run the Calculator
Execute `main.py` using your virtual environment:
```cmd
.venv\Scripts\python.exe main.py
```

## Example Output

Using the default sample values shown in the table above (`B1` = `2000.50`, `B2` = `500`, `B3` = `1100`), running `main.py` calculates:

$$2000.50 - 500 - 1100 = 400.50$$

**Sample Result:**
```text
Monthly Cash Flow: $400.50
```