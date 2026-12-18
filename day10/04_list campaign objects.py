class Campaign:

    def __init__(self, name, platform, budget, spend, revenue):
        self.name = name
        self.platform = platform
        self.budget = budget
        self.spend = spend
        self.revenue = revenue

    def roi(self):
        if self.spend == 0:
            return 0
        return ((self.revenue - self.spend) / self.spend) * 100

    def __str__(self):
        return f"Campaign: {self.name}, Platform: {self.platform}, ROI: {self.roi():.2f}%"

c1 = Campaign("Summer Sale", "Instagram", 10000, 8000, 15000)

c2 = Campaign("Diwali Sale", "Google", 20000, 10000, 30000)

c3 = Campaign("Winter Sale", "Facebook", 15000, 12000, 18000)

campaigns = [c1, c2, c3]

best_campaign = max(campaigns, key=lambda c: c.roi())
  
print("Best ROI Campaign:")
print(best_campaign)