name = input("Enter name: ").strip()
score = input("Enter score: ").strip()

with open('results.txt', 'a') as file:
    file.write(f"{name},{score}\n")

print(f"Successfully added {name},{score} to results.txt")
