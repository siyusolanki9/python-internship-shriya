class client:

    def    __init__(self,name,city,monthly_fee):
        self.name = name
        self.city = city
        self.monthly_fee = monthly_fee

    def annual_value(self):
        return self.monthly_fee * 12

    def details (self):
        print("clients name:",self.name)
        print("city:",self.city)
        print("monthly_fee:",self.monthly_fee)
        print("annual value:",self.annual_value())

c1 = client("shriya","rajkot",5000)

c1.details()


