from errores import (
    ISBNDuplicadoError,
    MiembroDuplicadoError,
    MiembroNoEncontradoError,
    MiembroConPrestamosError
)


class Biblioteca:

    def __init__(self):
        self.__libros = []
        self.__miembros = []

    # ======================================
    #               GETTERS
    # ======================================

    def get_libros(self):
        return self.__libros

    def get_miembros(self):
        return self.__miembros

    # ======================================
    #               AGREGAR LIBROS
    # ======================================

    def agregar_libro(self, libro):
        for l in self.__libros:
            if l.get_isbn() == libro.get_isbn():
                raise ISBNDuplicadoError(
                    "ISBN duplicado"
                )

        self.__libros.append(libro)

    # ======================================
    #            AGREGAR MIEMBROS
    # ======================================

    def agregar_miembro(self, miembro):
        for m in self.__miembros:
            if m.get_dni() == miembro.get_dni():
                raise MiembroDuplicadoError(
                    "Miembro duplicado"
                )

        self.__miembros.append(miembro)

    # ======================================
    #            ELIMINAR MIEMBRO
    # ======================================

    def eliminar_miembro(self, miembro):
        if miembro not in self.__miembros:
            raise MiembroNoEncontradoError(
                "Miembro inexistente"
            )

        if len(
            miembro.get_libros_prestados()
        ) > 0:
            raise MiembroConPrestamosError(
                "El miembro tiene libros prestados"
            )

        self.__miembros.remove(miembro)

    # ======================================
    #       PRESTAR LIBRO
    # ======================================

    def prestar_libro(self, libro, miembro):
        libro.prestar(miembro)
        miembro.agregar_libro(libro)

    # ======================================
    #       DEVOLVER LIBRO
    # ======================================

    def devolver_libro(self, libro, miembro):
        libro.devolver()
        miembro.quitar_libro(libro)

    # ======================================
    #       MOSTRAR LIBROS
    # ======================================

    def mostrar_libros(self):
        if len(self.__libros) == 0:
            print("""
                    No hay libros registrados
                """)
            return

        for libro in self.__libros:
            print(libro)

    # ======================================
    #       MOSTRAR MIEMBROS
    # ======================================

    def mostrar_miembros(self):
        if len(self.__miembros) == 0:
            print("""
                    No hay miembros registrados
                """)

            return

        for miembro in self.__miembros:
            print(miembro)
            libros = (
                miembro.get_libros_prestados()
            )

            if len(libros) == 0:
                print("""
                        Sin libros prestados
                    """)
            else:
                print("""
                        Libros prestados:
                    """)

                for libro in libros:
                    print(libro)