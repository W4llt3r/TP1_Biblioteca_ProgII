from biblioteca import Biblioteca
from libro import Libro
from miembro import Miembro

from errores import (
    BibliotecaError,
    LibroError,
    MiembroError
)
# ==========================================
#                  MENU
# ==========================================

def mostrar_menu():
    print("""
=========== BIBLIOTECA ===========
        1. Agregar libro
        2. Agregar miembro
        3. Prestar libro
        4. Devolver libro
        5. Mostrar libros
        6. Mostrar miembros
        7. Eliminar miembro
        8. Salir
==================================
""")

# ==========================================
#               BUSCAR LIBRO
# ==========================================

def buscar_libro(biblioteca, isbn):
    for libro in biblioteca.get_libros():
        if libro.get_isbn() == isbn:
            return libro
    return None

# ==========================================
#               BUSCAR MIEMBRO
# ==========================================

def buscar_miembro(biblioteca, dni):
    for miembro in biblioteca.get_miembros():
        if miembro.get_dni() == dni:
            return miembro
    return None

# ==========================================
#                   MAIN
# ==========================================

def main():
    biblioteca = Biblioteca()
    while True:
        mostrar_menu()
        opcion = input(
            "Seleccione opcion: "
        )
        
        match opcion:

            # ===============================
            #       AGREGAR LIBRO
            # ===============================
            
            case "1":
                try:
                    titulo = input(
                        "Titulo: "
                    )

                    autor = input(
                        "Autor: "
                    )

                    isbn = input(
                        "ISBN: "
                    )

                    libro = Libro(
                        titulo,
                        autor,
                        isbn
                    )

                    biblioteca.agregar_libro(
                        libro
                    )

                    print("""
                            Libro agregado correctamente
                        """)

                except (
                    BibliotecaError,
                    TypeError,
                    ValueError
                ) as e:
                    print(f"""
                            ERROR:{e}
                        """)
            # ===============================
            #       AGREGAR MIEMBRO
            # ===============================

            case "2":
                try:
                    nombre = input(
                        "Nombre: "
                    )
                    # Si da error por defecto el str parsear a INT
                    # try:
                    #     dni = int(
                    #         input("DNI: ")
                    #     )
                    # except Exception as e:
                    #         print(f"ingreso un DNI no numerico, intente nuevamente. Error {e}")
                            
                    # except ValueError:
                    #         print("DNI inválido")
                    #         continue visto por el profe

                    try:
                        dni = int(
                            input("DNI: ")
                            )

                    except ValueError:
                        print("""
                            DNI invalido.
                            Debe ingresar solo numeros.
                        """)
                        continue

                    miembro = Miembro(
                        nombre,
                        dni
                    )

                    biblioteca.agregar_miembro(
                        miembro
                    )

                    print("""
                            Miembro agregado correctamente
                        """)

                except (
                BibliotecaError,
                TypeError,
                ValueError
                            ) as e:
                    print(f"""
                            ERROR:{e}
                        """)

            # ===============================
            #       PRESTAR LIBRO
            # ===============================

            case "3":
                try:
                    isbn = input(
                        "ISBN del libro: "
                    )

                    #Si da error por defecto el str parsear a INT    
                    dni = int(
                        input("DNI del miembro: ")
                    )

                    libro = buscar_libro(
                        biblioteca,
                        isbn
                    )

                    miembro = buscar_miembro(
                        biblioteca,
                        dni
                    )

                    if libro is None:
                        raise LibroError(
                            "Libro inexistente"
                        )

                    if miembro is None:
                        raise MiembroError(
                            "Miembro inexistente"
                        )

                    biblioteca.prestar_libro(
                        libro,
                        miembro
                    )

                    print("""
                            Prestamo realizado
                        """)

                except (
                    BibliotecaError,
                    ValueError
                ) as e:
                    print(f"""
                            ERROR:{e}
                        """)

            # ===============================
            #       DEVOLVER LIBRO
            # ===============================

            case "4":
                try:
                    isbn = input(
                        "ISBN del libro: "
                    )

                    # Si da error por defecto el str parsear a INT
                    dni = int(
                        input("DNI del miembro: ")
                    )

                    libro = buscar_libro(
                        biblioteca,
                        isbn
                    )

                    miembro = buscar_miembro(
                        biblioteca,
                        dni
                    )

                    if libro is None:
                        raise LibroError(
                            "Libro inexistente"
                        )

                    if miembro is None:

                        raise MiembroError(
                            "Miembro inexistente"
                        )

                    biblioteca.devolver_libro(
                        libro,
                        miembro
                    )

                    print("""
                            Libro devuelto
                        """)

                except (
                    BibliotecaError,
                    ValueError
                ) as e:
                    print(f"""
                            ERROR:{e}
                        """)

            # ===============================
            #       MOSTRAR LIBROS
            # ===============================

            case "5":
                print("""
                        =========== LIBROS ===========
                    """)

                biblioteca.mostrar_libros()

            # ===============================
            #       MOSTRAR MIEMBROS
            # ===============================

            case "6":

                print("""
                    =========== MIEMBROS ===========
                    """)

                biblioteca.mostrar_miembros()

            # ===============================
            #       ELIMINAR MIEMBRO
            # ===============================

            case "7":
                #Si da error por defecto el str parsear a INT
                try:
                    dni = int(
                        input("DNI: ")
                    )

                    miembro = buscar_miembro(
                        biblioteca,
                        dni
                    )

                    if miembro is None:

                        raise MiembroError(
                            "Miembro inexistente"
                        )

                    biblioteca.eliminar_miembro(
                        miembro
                    )

                    print("""
                            Miembro eliminado
                        """)

                except (
                    BibliotecaError,
                    ValueError
                ) as e:
                    print(f"""
                            ERROR:{e}
                        """)

            # ===============================
            #           SALIR
            # ===============================

            case "8":
                print("""
                        Saliendo del sistema...
                    """)

                break

            # ===============================
            #       OPCION INVALIDA
            # ===============================

            case _:
                print("""
                        Opcion invalida
                    """)

# ==========================================
#              PUNTO DE ENTRADA
# ==========================================

if __name__ == "__main__":
    main()