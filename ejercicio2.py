class banda:
    def __init__(self, nombre, edad, instrumento):
        self.nombre = nombre
        self.edad = edad
        self.instrumento = instrumento

integrante1 = banda("omar", 19, "guitarra")
integrante2 = banda("Luis", 22, "bateria")

print("datos del primer integrante")
print(integrante1.nombre)
print(integrante1.edad)
print(integrante1.instrumento)

print("datos del segundo integrante")
print(integrante2.nombre)
print(integrante2.edad)
print(integrante2.instrumento)


class Libro:

    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas


libro1 = Libro("El principito", "Antoine de Saint-Exupéry", 96)
libro2 = Libro("1984", "George Orwell", 328)

print("datos del primer libro")
print(libro1.titulo)
print(libro1.autor)
print(libro1.paginas)

print("datos del segundo libro")
print(libro2.titulo)
print(libro2.autor)
print(libro2.paginas)