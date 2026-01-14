class Mashina:
    def __init__(self, rang, model, tezlik):
        self.rang = rang
        self.model = model
        self.tezlik = tezlik

gentra = Mashina("qora", "Gentra", 200)
damas = Mashina("oq", "Damas", 80)
bmw = Mashina("qora", "BMW M5", 250)

print(f"Gentraning rangi: {gentra.rang}")
print(f"Gentraning modeli: {gentra.model}")
print(f"Gentraning tezligi: {gentra.tezlik}")
print("-"*20)
print(f"Damasning rangi: {damas.rang}")
print(f"Damasning modeli: {damas.model}")
print(f"Damasning tezligi: {damas.tezlik}")
print("-"*20)
print(f"BMW'ning rangi: {bmw.rang}")
print(f"BMW'ning modeli: {bmw.model}")
print(f"BMW'ning tezligi: {bmw.tezlik}")