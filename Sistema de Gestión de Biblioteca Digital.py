# ===============================
# Sistema de Gestión de Biblioteca Digital
# ===============================

# Clase Libro
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # Usamos una tupla para los datos inmutables (titulo, autor)
        self.info = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn

    def __str__(self):
        return f"[{self.isbn}] {self.info[0]} - {self.info[1]} ({self.categoria})"


# Clase Usuario
class Usuario:
    def __init__(self, nombre, user_id):
        self.nombre = nombre
        self.user_id = user_id
        self.libros_prestados = []  # Lista de libros prestados

    def prestar_libro(self, libro):
        self.libros_prestados.append(libro)

    def devolver_libro(self, isbn):
        for libro in self.libros_prestados:
            if libro.isbn == isbn:
                self.libros_prestados.remove(libro)
                return libro
        return None

    def listar_libros(self):
        if not self.libros_prestados:
            return "No tiene libros prestados."
        return "\n".join(str(libro) for libro in self.libros_prestados)


# Clase Biblioteca
class Biblioteca:
    def __init__(self):
        self.libros = {}       # Diccionario {isbn: Libro}
        self.usuarios = {}     # Diccionario {user_id: Usuario}
        self.ids_usuarios = set()  # Conjunto para asegurar IDs únicos

    # ---------- Gestión de libros ----------
    def agregar_libro(self, libro):
        if libro.isbn in self.libros:
            print("❌ El libro ya está registrado en la biblioteca.")
        else:
            self.libros[libro.isbn] = libro
            print(f"✅ Libro agregado: {libro}")

    def quitar_libro(self, isbn):
        if isbn in self.libros:
            eliminado = self.libros.pop(isbn)
            print(f"📕 Libro eliminado: {eliminado}")
        else:
            print("❌ No se encontró el libro con ese ISBN.")

    # ---------- Gestión de usuarios ----------
    def registrar_usuario(self, usuario):
        if usuario.user_id in self.ids_usuarios:
            print("❌ El ID de usuario ya existe.")
        else:
            self.usuarios[usuario.user_id] = usuario
            self.ids_usuarios.add(usuario.user_id)
            print(f"✅ Usuario registrado: {usuario.nombre} (ID: {usuario.user_id})")

    def dar_baja_usuario(self, user_id):
        if user_id in self.usuarios:
            eliminado = self.usuarios.pop(user_id)
            self.ids_usuarios.remove(user_id)
            print(f"👤 Usuario dado de baja: {eliminado.nombre}")
        else:
            print("❌ Usuario no encontrado.")

    # ---------- Préstamos ----------
    def prestar_libro(self, user_id, isbn):
        if user_id not in self.usuarios:
            print("❌ Usuario no encontrado.")
            return
        if isbn not in self.libros:
            print("❌ Libro no disponible.")
            return

        usuario = self.usuarios[user_id]
        libro = self.libros.pop(isbn)  # Se quita del inventario
        usuario.prestar_libro(libro)
        print(f"📖 Libro prestado: {libro} → {usuario.nombre}")

    def devolver_libro(self, user_id, isbn):
        if user_id not in self.usuarios:
            print("❌ Usuario no encontrado.")
            return

        usuario = self.usuarios[user_id]
        libro = usuario.devolver_libro(isbn)
        if libro:
            self.libros[isbn] = libro  # Vuelve al inventario
            print(f"📚 Libro devuelto: {libro} ← {usuario.nombre}")
        else:
            print("❌ El usuario no tiene ese libro prestado.")

    # ---------- Búsquedas ----------
    def buscar_por_titulo(self, titulo):
        return [libro for libro in self.libros.values() if titulo.lower() in libro.info[0].lower()]

    def buscar_por_autor(self, autor):
        return [libro for libro in self.libros.values() if autor.lower() in libro.info[1].lower()]

    def buscar_por_categoria(self, categoria):
        return [libro for libro in self.libros.values() if categoria.lower() == libro.categoria.lower()]

    # ---------- Listar libros prestados ----------
    def listar_libros_usuario(self, user_id):
        if user_id in self.usuarios:
            usuario = self.usuarios[user_id]
            print(f"📚 Libros prestados a {usuario.nombre}:")
            print(usuario.listar_libros())
        else:
            print("❌ Usuario no encontrado.")


# ===============================
# Pruebas del sistema
# ===============================

if __name__ == "__main__":
    # Crear biblioteca
    biblio = Biblioteca()

    # Crear libros
    libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", "Novela", "ISBN001")
    libro2 = Libro("El Principito", "Antoine de Saint-Exupéry", "Infantil", "ISBN002")
    libro3 = Libro("Python para Todos", "Raúl González", "Programación", "ISBN003")

    # Agregar libros
    biblio.agregar_libro(libro1)
    biblio.agregar_libro(libro2)
    biblio.agregar_libro(libro3)

    # Crear usuarios
    user1 = Usuario("Ana", "U001")
    user2 = Usuario("Carlos", "U002")

    # Registrar usuarios
    biblio.registrar_usuario(user1)
    biblio.registrar_usuario(user2)

    # Prestar libros
    biblio.prestar_libro("U001", "ISBN001")
    biblio.prestar_libro("U002", "ISBN002")

    # Listar libros prestados
    biblio.listar_libros_usuario("U001")
    biblio.listar_libros_usuario("U002")

    # Devolver libro
    biblio.devolver_libro("U001", "ISBN001")

    # Buscar libros
    print("\n🔍 Búsqueda por título 'Python':")
    for libro in biblio.buscar_por_titulo("Python"):
        print(libro)

    print("\n🔍 Búsqueda por autor 'Gabriel':")
    for libro in biblio.buscar_por_autor("Gabriel"):
        print(libro)

    print("\n🔍 Búsqueda por categoría 'Novela':")
    for libro in biblio.buscar_por_categoria("Novela"):
        print(libro)
