class Campaign:

    def __init__(self, name, platform, budget, spend, revenue):
        self.name = name
        self.platform = platform
        self.budget = budget
        self.spend = spend
        self.revenue = revenue

    def remaining_budget(self):
        return self.budget - self.spend

    def roi(self):
        if self.spend == 0:
            return 0
        return ((self.revenue - self.spend) / self.spend) * 100

    def is_over_budget(self):
        return self.spend > self.budget

    def __str__(self):
        return f"""
        Campaign Name: {self.name}
        Platform: {self.platform}
        Budget: Rs.{self.budget}
        Spend: Rs.{self.spend}
        Revenue: Rs.{self.revenue}
        Remaining Budget: Rs.{self.remaining_budget()}
        ROI: {self.roi():.2f}%
        Over Budget: {self.is_over_budget()}
        """


c1 = Campaign("Summer Sale", "Instagram", 10000, 8000, 15000)

c2 = Campaign("Diwali Sale", "Google", 20000, 22000, 30000)

c3 = Campaign("Winter Sale", "Facebook", 15000, 10000, 18000)

print(c1)
print(c2)
print(c3)