
# Campaign class
class Campaign:
    def __init__(self, name, budget, spend, revenue):
        self.name = name
        self.budget = budget
        self.spend = spend
        self.revenue = revenue


# Client class
class Client:
    def __init__(self, name):
        self.name = name
        self.campaigns = []

    # Add campaign
    def add_campaign(self, campaign):
        self.campaigns.append(campaign)

    # Calculate total spend
    def total_spend(self):
        total = 0
        for campaign in self.campaigns:
            total += campaign.spend
        return total

    # Calculate total revenue
    def total_revenue(self):
        total = 0
        for campaign in self.campaigns:
            total += campaign.revenue
        return total


# Create campaign objects
c1 = Campaign("SEO", 15000, 10000, 25000)
c2 = Campaign("Social Media", 10000, 8000, 20000)
c3 = Campaign("Google Ads", 20000, 15000, 40000)

# Create client
client = Client("ABC Company")

# Add campaigns
client.add_campaign(c1)
client.add_campaign(c2)
client.add_campaign(c3)

# Display results
print("Client Name:", client.name)
print("Total Spend:", client.total_spend())
print("Total Revenue:", client.total_revenue())
