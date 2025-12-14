import pulp

model = pulp.LpProblem("Maximize Profit", pulp.LpMaximize)

lemonade = pulp.LpVariable('A', lowBound=0, cat='Integer')
juice = pulp.LpVariable('B', lowBound=0, cat='Integer')

# Target function
model += lemonade + juice

# Limits
model += 2 * lemonade + 1 * juice <= 100  # water: 100
model += 1 * lemonade <= 50  # sugar: 50
model += 1 * lemonade <= 30  # lemon juice: 30
model += 2 * juice <= 40  # fruit puree: 40

model.solve()

print("Max profit:", model.objective.value())
print("Lemonade:", lemonade.varValue)
print("Juice:", juice.varValue)
