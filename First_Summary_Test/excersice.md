 # Python 3-Day Mastery Project: Global Exchange & Inventory CLI

This exercise integrates everything you've learned over the last three days: basics, data structures, file handling, and external API integration.

## 📋 Project Overview
Build a CLI tool that manages a product inventory, fetches real-time currency exchange rates from an API, calculates the total value of stock in a foreign currency, and saves a summary report to a text file.

---

## 🛠️ Phase 1: Environment Setup (Day 3 Topics)
Before writing code, prepare your workspace:
1. **Create a project folder:** `mkdir python_project && cd python_project`
2. **Set up a Virtual Environment:**
   - Windows: `python -m venv venv` then `.\\venv\\Scripts\\activate`
   - Mac/Linux: `python3 -m venv venv` then `source venv/bin/activate`
3. **Install Dependencies:**
   - Use `pip` to install the `requests` library: `pip install requests`

---

## 🏗️ Phase 2: Core Requirements

### 1. Data Structures (Day 2)
Define a variable called `inventory`. It should be a **list of dictionaries**. Each dictionary represents a product:
- `name` (string)
- `price_usd` (float)
- `quantity` (int)

### 2. Logic & Control Flow (Day 1)
- Write a **function** `calculate_total(items, rate)` that:
    - Uses a **loop** to iterate through the list.
    - Multiplies `price * quantity * rate` for each item.
    - Returns the sum total.
- Use a **while loop** to keep the CLI running until the user chooses to "Exit".

### 3. External API Integration (Day 3)
- Use the `requests` library to fetch data from: `https://open.er-api.com/v6/latest/USD`
- This API returns a JSON object. Extract the conversion rate for a currency (e.g., `EUR`, `GBP`, or `JPY`).

### 4. File Handling & User Input (Day 2)
- Use `input()` to prompt the user for actions: `[1] View Inventory`, `[2] Generate Report`, `[3] Exit`.
- If the user selects "Generate Report", use **File I/O** (`with open(...)`) to save a formatted string to `inventory_report.txt`.

---

## ⌨️ Starter Code Template

```python
import requests

def get_live_rate(target_currency):
    \"\"\"Fetches the exchange rate for USD to target_currency.\"\"\"
    url = "[https://open.er-api.com/v6/latest/USD](https://open.er-api.com/v6/latest/USD)"
    try:
        response = requests.get(url)
        data = response.json()
        return data['rates'].get(target_currency, 1.0)
    except Exception as e:
        print(f"Error fetching API: {e}")
        return 1.0

def main():
    # TODO: Define inventory list of dicts
    inventory = [] 

    while True:
        print("\\n--- Inventory Manager ---")
        print("1. View Inventory")
        print("2. Save Report to File")
        print("3. Exit")
        
        choice = input("Select an option: ")

        if choice == '1':
            # TODO: Loop through inventory and print details
            pass
        elif choice == '2':
            # TODO: Get API rate, calculate total, and write to report.txt
            pass
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()