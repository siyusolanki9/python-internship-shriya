
# Marketing Performance Calculator

impressions = int(input("Enter total impressions: "))
clicks = int(input("Enter total clicks: "))
spend = float(input("Enter total advertising spend (₹): "))
leads = int(input("Enter total leads: "))

# Calculate CTR
if impressions > 0:
    ctr = (clicks / impressions) * 100
else:
    ctr = 0

# Calculate CPC
if clicks > 0:
    cpc = spend / clicks
else:
    cpc = 0

# Calculate Cost Per Lead
if leads > 0:
    cpl = spend / leads
else:
    cpl = 0

# Display Results
print("\n----- Marketing Report -----")
print(f"CTR: {ctr:.2f}%")
print(f"CPC: ₹{cpc:.2f}")
print(f"Cost Per Lead: ₹{cpl:.2f}")

# One-line Summary
print(f"\nSummary: CTR = {ctr:.2f}% | CPC = ₹{cpc:.2f} | CPL = ₹{cpl:.2f}")