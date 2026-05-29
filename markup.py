print("Thanks for using Elijah's Markup Calculator!")
# Ask for how much the product is being sold for and then convert string to number
sell = float(input("What the product is sold for: "))
# Ask for how much the product was bought by the retailer for and then convert string to number
cost = float(input("How much the product was bought (by the retailer) for: "))
# Equation is selling price minus cost divided by cost times 100 -- find numerator for that equation first
numerator = (sell-cost)
# Now find the decimal for markup
decimal = (numerator/cost)
# Now make decimal into percentage
markup = (decimal*100)
print(f"The markup percentage is: ",markup,"%.")