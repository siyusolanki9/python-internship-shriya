class Campaign:
    def __init__(self, name, budget, spend, revenue):
        self.name = name
        self.budget = budget
        self.spend = spend
        self.revenue = revenue

class Client:
    def __init__(self, name):
        self.name = name
        self.campaigns = []

    def add_campaign(self, campaign):
        self.campaigns.append(campaign)

    def total_spend(self):
        return sum(c.spend for c in self.campaigns)

    def total_revenue(self):
        return sum(c.revenue for c in self.campaigns)


client1 = Client("ABC Company")
client2 = Client("XYZ Company")
client3 = Client("Bright Solutions")

client1.add_campaign(Campaign("SEO", 15000, 10000, 25000))
client1.add_campaign(Campaign("Google Ads", 20000, 15000, 40000))

client2.add_campaign(Campaign("Facebook Ads", 12000, 8000, 20000))
client2.add_campaign(Campaign("Instagram", 10000, 7000, 18000))

client3.add_campaign(Campaign("Content Marketing", 18000, 12000, 30000))
client3.add_campaign(Campaign("Email Marketing", 8000, 5000, 15000))

clients = [client1, client2, client3]

print("=" * 85)
print("                             CLIENT CAMPAIGN SUMMARY")
print("=" * 85)

print(f"{'Client':<20} {'Campaign':<20} {'Budget':>10} {'Spend':>10} {'Revenue':>10}")
print("-" * 85)

for client in clients:
    for campaign in client.campaigns:
        print(f"{client.name:<20} {campaign.name:<20} "
              f"{campaign.budget:>10} {campaign.spend:>10} "
              f"{campaign.revenue:>10}")

    print("-" * 85)
    print(f"{'TOTAL ' + client.name:<40} "
          f"{'':>10} {client.total_spend():>10} "
          f"{client.total_revenue():>10}")
    print("-" * 85)
