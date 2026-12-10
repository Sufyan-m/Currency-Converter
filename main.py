import requests

from_currency = input("Convert from: ").strip().upper()
to_currency = input("Convert to: ").strip().upper()

try:
    amount = float(input("Enter amount: "))
except ValueError:
    print("Please enter a valid number!")
    exit()

try:
    response = requests.get(
        f"https://open.er-api.com/v6/latest/{from_currency}",
        timeout=10
    )

    response.raise_for_status()
    data = response.json()

    if data.get("result") != "success":
        print("Invalid source currency!")
    else:
        rate = data["rates"].get(to_currency)

        if rate is None:
            print("Invalid target currency!")
        else:
            converted_amount = amount * rate
            print(f"Converted amount: {converted_amount:.2f} {to_currency}")

except requests.exceptions.RequestException:
    print("Network error! Please check your internet.")
