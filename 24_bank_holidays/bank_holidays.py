import holidays
print('HOLIDAYS UK 2027')
uk = holidays.UnitedKingdom(subdiv="ENG", years=2027)# subdiv="ENG","WLS","SCT","NIR"
for day, name in sorted(uk.items()):
    print(day, name)
print(f"{'UK holidays':<12}" + f"{len(uk)}")

print('HOLIDAYS PL 2027')
pl = holidays.Poland(years=2027)
for day, name in sorted(pl.items()):
    print(day, name)
print(f"{'PL holidays':<12}" + f"{len(pl)}")