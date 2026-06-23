import requests

inventory=[
    {"name": "Whey Protein Isolate", "price_usd": 54.99, "quantity": 25},
    {"name": "Organic Quinoa Bowl", "price_usd": 14.50, "quantity": 40},
    {"name": "Begena Tuning Pegs", "price_usd": 12.00, "quantity": 15},
    {"name": "Luxury Gift Basket", "price_usd": 85.00, "quantity": 10},
    {"name": "Mechanical Keyboard", "price_usd": 120.00, "quantity": 5}
]

def calculate_total(items,rate):
    total=0
    for item in items:
        total+=item["price_usd"]*item["quantity"]*rate
    return total


def get_ETB_rate():
    url ="https://open.er-api.com/v6/latest/USD"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        etb = data["rates"]["ETB"]
    except requests.exceptions.RequestException as e:
        print(e)

    return etb
def view_inventory():
    rate = get_ETB_rate()
    total = calculate_total(inventory, rate)
    print(f"\n--- Current Inventory Status ---")
    for item in inventory:
        print(f"{item['name']}: {item['quantity']} units")
    print(f"Total Value: {total:,.2f} ETB")


def generate_report():
    rate = get_ETB_rate()
    total = calculate_total(inventory, rate)
    with open("inventory_report.txt", "w") as f:
        f.write("Inventory Report\n" + "="*20 + "\n")
        f.write(f"Total Stock Value: {total:,.2f} ETB")
    print("Report saved to inventory_report.txt")

def start_cli():
    while True: # Added loop to keep the program running
        print("\n[1] View Inventory\n[2] Generate Report\n[3] Exit")
        try:
            choice = input("Enter your choice: ") # input() returns string by default
            if choice == "1":
                view_inventory()
            elif choice == "2":
                generate_report()
            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Invalid choice, try again.")
        except ValueError:
            print("Please enter a number.")

start_cli()