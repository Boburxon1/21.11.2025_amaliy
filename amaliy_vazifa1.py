class Compressor:
    count = 0
    def __init__(self, name, dob, country):
        self.name = name
        self.dob = dob
        self.country = country
        Compressor.count +=1


print(Compressor.count)

c1 = Compressor("Ludvig van Beethoven", 1770, "Germany")
print(Compressor.count)

c2 = Compressor("Wolfgang Amadeus Mozart", 1756, "Austria")
c3 = Compressor("Johannes Brahms", 1833, "Germany")
print(Compressor.count)

        