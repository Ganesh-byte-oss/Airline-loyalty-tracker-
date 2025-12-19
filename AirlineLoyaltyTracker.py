from datetime import datetime

# Tier multiplier lambda
tier_multiplier = lambda tier: 1.0 if tier == "Silver" else 1.5 if tier == "Gold" else 2.0
class Customer:
    def __init__(self, cid, name, email, tier, points=0):
        self.cid = cid
        self.name = name
        self.email = email
        self.tier = tier
        self.points = points
    
    def earn_points(self, distance):
        earned = int(distance * tier_multiplier(self.tier) * 0.15)
        self.points += earned
        return earned
    
    def redeem_points(self, pts):
        if pts <= self.points:
            self.points -= pts
            return True
        return False
    
    def display(self):
        print(f"{self.cid} | {self.name} | {self.tier} | Points: {self.points}")

# LoyaltyTracker class 
class LoyaltyTracker:
    def __init__(self):
        self.customers = []
    
    def add_customer(self, cid, name, email, tier, points=0):
        # Check if customer exists
        for c in self.customers:
            if c.cid == cid:
                print("❌ Customer already exists!")
                return
        # Add new customer
        self.customers.append(Customer(cid, name, email, tier, points))
        print("✅ Customer registered!")
    
    def earn_points(self, cid, distance):
        for c in self.customers:
            if c.cid == cid:
                earned = c.earn_points(distance)
                print(f"✈️ Points Earned: {earned}")
                print(f"💰 Total Points: {c.points}")
                return
        print("❌ Customer not found!")
    
    def redeem_points(self, cid, pts):
        for c in self.customers:
            if c.cid == cid:
                if c.redeem_points(pts):
                    print("✅ Points redeemed!")
                else:
                    print("❌ Insufficient points!")
                return
        print("❌ Customer not found!")
    
    def show_customers(self):
        print("\n📋 CUSTOMER LIST")
        print("-" * 50)
        for c in self.customers:
            c.display()
    
    def generate_report(self):
        if not self.customers:
            print("No customers!")
            return
        
        print("\n📊 LOYALTY REPORT")
        tier_count = {}
        total_points = 0
        
        for c in self.customers:
            tier_count[c.tier] = tier_count.get(c.tier, 0) + 1
            total_points += c.points
        
        print(f"Total Customers: {len(self.customers)}")
        print(f"Average Points: {total_points // len(self.customers)}")
        print("Tier Distribution:")
        for tier, count in tier_count.items():
            print(f"  {tier}: {count}")
tracker = LoyaltyTracker()

print("✈️ AIRLINE LOYALTY POINTS TRACKER")
while True:
    print("\n1. Add Customer  2. Earn Points  3. Redeem Points")
    print("4. View List     5. Report       6. Exit")
    
    choice = input("Choose (1-6): ").strip()
    
    if choice == '1':
        cid = input("Customer ID: ")
        name = input("Name: ")
        email = input("Email: ")
        tier = input("Tier (Silver/Gold/Platinum): ")
        tracker.add_customer(cid, name, email, tier)
    
    elif choice == '2':
        cid = input("Customer ID: ")
        distance = int(input("Distance (km): "))
        tracker.earn_points(cid, distance)
    
    elif choice == '3':
        cid = input("Customer ID: ")
        pts = int(input("Points to redeem: "))
        tracker.redeem_points(cid, pts)
    
    elif choice == '4':
        tracker.show_customers()
    
    elif choice == '5':
        tracker.generate_report()
    
    elif choice == '6':
        print("👋 Goodbye!")
        break
    
    else:
        print("❌ Invalid choice!")