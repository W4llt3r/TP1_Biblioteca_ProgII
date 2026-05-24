# ==========================================
# EXCEPCION BASE DEL SISTEMA
# ==========================================

class BibliotecaError(Exception):
    pass

# ==========================================
# ERRORES DE LIBROS
# ==========================================

class LibroError(BibliotecaError):
    pass

class LibroNoDisponibleError(LibroError):

    def __init__(self, titulo):

        super().__init__(
            f"El libro '{titulo}' no esta disponible"
        )

class LibroNoEncontradoError(LibroError):
    pass

class ISBNDuplicadoError(LibroError):
    pass

# ==========================================
# ERRORES DE MIEMBROS
# ==========================================

class MiembroError(BibliotecaError):
    pass

class MiembroNoEncontradoError(MiembroError):
    pass

class MiembroDuplicadoError(MiembroError):
    pass

class MiembroConPrestamosError(MiembroError):
    pass