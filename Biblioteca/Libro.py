class Libro:
    def __init__(self, isbn, titulo, autor, genero, popular=False):
        self.__isbn = isbn
        self.__titulo = titulo
        self.__autor = autor
        self.__genero = genero
        self.__popular = popular

    # Getters
    def get_isbn(self):
        return self.__isbn

    def get_titulo(self):
        return self.__titulo

    def get_autor(self):
        return self.__autor

    def get_genero(self):
        return self.__genero

    def es_popular(self):
        return self.__popular

    # Setters
    def set_isbn(self, isbn):
        self.__isbn = isbn

    def set_titulo(self, titulo):
        self.__titulo = titulo

    def set_autor(self, autor):
        self.__autor = autor

    def set_genero(self, genero):
        self.__genero = genero

    def set_popular(self, popular):
        self.__popular = popular

    def __str__(self):
        popular_tag = " ⭐ [POPULAR]" if self.__popular else ""
        return f'"{self.__titulo}" de {self.__autor}{popular_tag}'
