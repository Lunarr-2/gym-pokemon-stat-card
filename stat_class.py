class Stats:
    def __init__(self, name, bench, deadlift, squat):
        self.name = name
        self.bench = bench
        self.deadlift = deadlift
        self.squat = squat


    # def __str__(self):
    #     return f"HP: {self.hp}, Attack: {self.attack}, Defense: {self.defense}, "

Tolu = Stats("Tolu", bench=200,deadlift=300, squat=400)

print(f"Bench: {Tolu.bench} kg")
print(f"Squat: {Tolu.squat} kg")