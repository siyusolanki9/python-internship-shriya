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


    def details(self):
        print("Campaign:", self.name)
        print("Platform:", self.platform)
        print("Budget:", self.budget)
        print("Spend:", self.spend)
        print("Revenue:", self.revenue)
        print("Remaining Budget:", self.remaining_budget())
        print("ROI:", self.roi(), "%")
        print("Over Budget:", self.is_over_budget())


c1 = Campaign("Summer Sale", "Instagram", 10000, 8000, 15000)

c1.details()