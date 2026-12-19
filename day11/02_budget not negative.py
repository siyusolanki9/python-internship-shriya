class Campaign:
    def __init__(self, name, budget):
        self.name = name
        self.__budget = budget

    def budget(self):
        return self.__budget

    def budget(self, value):
        if value < 0:
            raise ValueError("Budget cannot be negative!")
        self.__budget = value

    def describe(self):
        print("Campaign:", self.name)
        print("Budget:", self.budget)

class Campaign:
    def __init__(self, name, budget):
        self.name = name
        self.budget = budget

    def describe(self):
        print("Campaign Name:", self.name)
        print("Budget:", self.budget)


class SEOCampaign(Campaign):
    def __init__(self, name, budget, keywords_tracked, avg_position):
        super().__init__(name, budget)
        self.keywords_tracked = keywords_tracked
        self.avg_position = avg_position

    def describe(self):
        print("SEO Campaign")
        print("Name:", self.name)
        print("Budget:", self.budget)
        print("Keywords Tracked:", self.keywords_tracked)
        print("Average Position:", self.avg_position)


class SocialCampaign(Campaign):
    def __init__(self, name, budget, followers_gained, posts_per_week):
        super().__init__(name, budget)
        self.followers_gained = followers_gained
        self.posts_per_week = posts_per_week

    def describe(self):
        print("Social Campaign")
        print("Name:", self.name)
        print("Budget:", self.budget)
        print("Followers Gained:", self.followers_gained)
        print("Posts Per Week:", self.posts_per_week)


seo = SEOCampaign("Google SEO", 15000, 50, 5)
social = SocialCampaign("Instagram Ads", 10000, 500, 4)

seo.describe()
print()
social.describe()

seo.budget = 20000
print("Updated Budget:", seo.budget)