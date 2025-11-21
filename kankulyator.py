class Hisob:
    def qosh(self, a, b):
        return a + b

    def ayir(self, a, b):
        return a - b

    def kopaytir(self, a, b):
        return a * b

    def bol(self, a, b):
        return a / b

x = float(input("Birinchi sonni kiriting: "))
y = float(input("Ikkinchi sonni kiriting: "))
h = Hisob()
print(h.qosh(x, y))
print(h.ayir(x, y))
print(h.kopaytir(x, y))
print(h.bol(x, y))
