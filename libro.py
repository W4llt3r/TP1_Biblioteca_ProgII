from errores import LibroNoDisponibleError

class Libro:
    def __init__(self, titulo, autor, isbn):
        self.set_titulo(titulo)
        self.set_autor(autor)
        self.set_isbn(isbn)

        self.__disponible = True
        self.__prestado_a = None

    # ======================================
    #               SETTERS
    # ======================================

    def set_titulo(self, titulo):
        if not isinstance(titulo, str):
            raise TypeError(
                "El titulo debe ser texto"
            )

        if titulo.strip() == "":
            raise ValueError(
                "Titulo vacio"
            )

        self.__titulo = titulo

    def set_autor(self, autor):
        if not isinstance(autor, str):
            raise TypeError(
                "El autor debe ser texto"
            )

        if autor.strip() == "":
            raise ValueError(
                "Autor vacio"
            )

        self.__autor = autor
    
    # == Validar el ISBN para que no sea vacio ni texto 
    # def set_isbn(self, isbn):
    #     if not isinstance(isbn, str):
    #         raise TypeError(
    #             "El ISBN debe contener solo numeros"
    #         )
        
    #     if isbn.strip() == "":
    #         raise ValueError(
    #             "ISBN vacio"
    #         )
        
    #     if not isbn.isdigit():
    #         raise ValueError(
    #             "El ISBN debe contener solo numeros"
    #         )

    #     if len(isbn) < 13:
    #         raise ValueError(
    #             "No puede contener menos de 13 numeros"
    #         )
        
    #     isbn = int(isbn)
    #     if len(str(isbn)) > 13:
    #         raise ValueError(
    #             "No puede contener mas de 13 numeros"
    #         )

    #     self.__isbn = isbn modificado por errores. 
    def set_isbn(self, isbn):
        if not isinstance(isbn, str):
            raise TypeError(
                            "El ISBN debe ser texto"
                            )

        if isbn.strip() == "":
            raise ValueError(
                            "ISBN vacio"
                            )

        if not isbn.isdigit():
            raise ValueError(
                        "El ISBN debe contener solo numeros"
                        )

        if len(isbn) < 13:
            raise ValueError(
                            "El ISBN debe tener 13 numeros"
                            )

        if len(isbn) > 13:
            raise ValueError(
                            "El ISBN no puede tener mas de 13 numeros"
                            )

        self.__isbn = isbn

    # ======================================
    #               GETTERS
    # ======================================

    def get_titulo(self):
        return self.__titulo

    def get_autor(self):
        return self.__autor

    def get_isbn(self):
        return self.__isbn

    def get_disponible(self):
        return self.__disponible

    def get_prestado_a(self):
        return self.__prestado_a

    # ======================================
    #               METODOS
    # ======================================

    def prestar(self, miembro):
        if not self.__disponible:
            raise LibroNoDisponibleError(
                self.__titulo
            )

        self.__disponible = False
        self.__prestado_a = miembro

    def devolver(self):
        self.__disponible = True
        self.__prestado_a = None

    # ======================================
    #               STR
    # ======================================

    def __str__(self):
        estado = "Disponible"

        if not self.__disponible:
            estado = (
                f"Prestado a "
                f"{self.__prestado_a.get_nombre()}"
            )

        return (
            f"Titulo: {self.__titulo} | "
            f"Autor: {self.__autor} | "
            f"ISBN: {self.__isbn} | "
            f"Estado: {estado}"
        )