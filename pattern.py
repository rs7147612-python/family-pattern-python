family_names = ["Sharma", "Verma", "Gupta", "Singh"]

for i in range(len(family_names)):
    for j in range(i + 1):
        print(family_names[j], end=" ")
    print()
