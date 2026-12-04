rupees = float(input("Enter amount in Rupees: "))

exchange_rate = 0.012  # Example rate: 1 INR = 0.012 USD

dollars = rupees * exchange_rate

print(f"Amount in Dollars: ${dollars:.2f}")