class Miembro:

    def __init__(self, nombre, dni):
        self.set_nombre(nombre)
        self.set_dni(dni)

        self.__libros_prestados = []

    # ======================================
    # SETTERS
    # ======================================

    def set_nombre(self, nombre):
        if not isinstance(nombre, str):
            raise TypeError(
                "El nombre debe ser texto"
            )

        if nombre.strip() == "":
            raise ValueError(
                "Nombre vacio"
            )

        self.__nombre = nombre

    # def set_dni(self, dni):
    #     if not isinstance(dni, int): 
    #         raise TypeError(
    #             "El DNI debe ser numerico"
    #         )

    #     if dni <= 0:
    #         raise ValueError(
    #             "DNI invalido"
    #         )
        
    #     if len(str(dni)) < 8:
    #         raise ValueError(
    #             "No puede contener menos de 8 numero"
    #         )

    #     if len(str(dni)) > 8:
    #         raise ValueError(
    #             "No puede contener mas de 8 numero"
    #         )

    #     self.__dni = dni modificado por errores.

    def set_dni(self, dni):
        if not isinstance(dni, int):
            raise TypeError(
                            "El DNI debe ser numerico"
                            )

        if dni <= 0:
            raise ValueError(
                            "DNI invalido"
        )

        if len(str(dni)) < 8:
            raise ValueError(
                            "El DNI debe tener 8 numeros"
                            )

        if len(str(dni)) > 8:
            raise ValueError(
                            "El DNI no puede tener mas de 8 numeros"
                            )

        self.__dni = dni






    # ======================================
    # GETTERS
    # ======================================

    def get_nombre(self):
        return self.__nombre

    def get_dni(self):
        return self.__dni

    def get_libros_prestados(self):
        return self.__libros_prestados

    # ======================================
    # METODOS
    # ======================================

    def agregar_libro(self, libro):
        if libro not in self.__libros_prestados:
            self.__libros_prestados.append(libro)

    def quitar_libro(self, libro):
        if libro in self.__libros_prestados:
            self.__libros_prestados.remove(libro)

    # ======================================
    # STR
    # ======================================

    def __str__(self):

        return (
            f"Nombre: {self.__nombre} | "
            f"DNI: {self.__dni}"
        )