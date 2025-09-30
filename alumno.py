CAMPOS = ["codigo", "nombre", "carrera", "semestre", "email",
          "telefono", "tipo_sangre", "documento", "activo"]

TIPOS_SANGRE = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]

# ====== Datos de ejemplo ======
def datos_demo():
    return [
        {"codigo": "A001", "nombre": "Ana Perez", "carrera": "SIS", "semestre": 1,
         "email": "ana@ucb.bo", "telefono": "76543210", "tipo_sangre": "O+",
         "documento": "12345678", "activo": True},
        {"codigo": "A002", "nombre": "Luis Rivera", "carrera": "SIS", "semestre": 2,
         "email": "luis@ucb.bo", "telefono": "71234567", "tipo_sangre": "A+",
         "documento": "23456789", "activo": True},
        {"codigo": "A003", "nombre": "Carla Gomez", "carrera": "ADM", "semestre": 3,
         "email": "carla@ucb.bo", "telefono": "78901234", "tipo_sangre": "B-",
         "documento": "34567890", "activo": True},
    ]

# ====== Helpers ======
def buscar_por_codigo(data, codigo):
    return next((i for i, a in enumerate(data) if a["codigo"] == codigo), -1)

def _leer_validado(prompt, validacion, msg_error, defecto=None, transformar=lambda x: x):
    while True:
        v = input(f"{prompt} ").strip()
        if v == "" and defecto is not None:
            return defecto
        if validacion(v):
            return transformar(v)
        print("  *", msg_error)

# ====== Operaciones CRUD ======
def registrar(data):
    print("\n> Registrar alumno")
    codigo = _leer_validado("Código:", lambda x: x and buscar_por_codigo(data, x) == -1,
                            "Código vacío o duplicado")
    nombre = _leer_validado("Nombre:", lambda x: x != "", "No puede estar vacío")
    carrera = _leer_validado("Carrera:", lambda x: x != "", "No puede estar vacío")
    semestre = _leer_validado("Semestre:", lambda x: x.isdigit() and int(x) >= 1,
                              "Debe ser número >=1", transformar=int)
    email = _leer_validado("Email:", lambda x: "@" in x, "Debe contener @")
    telefono = _leer_validado("Teléfono:", lambda x: x.isdigit() and len(x) >= 7,
                              "Sólo dígitos, min 7")
    tipo_sangre = _leer_validado("Tipo sangre:", lambda x: x.upper() in TIPOS_SANGRE,
                                 "Debe ser válido", transformar=lambda x: x.upper())
    documento = _leer_validado("Documento:", lambda x: x.isdigit() and len(x) >= 6,
                               "Sólo números (mín 6)")
    activo = _leer_validado("¿Activo? (s/n):", lambda x: x.lower() in ["s","n"],
                            "Responde s/n", "s", transformar=lambda x: x.lower()=="s")
    data.append({"codigo": codigo, "nombre": nombre, "carrera": carrera,
                 "semestre": semestre, "email": email, "telefono": telefono,
                 "tipo_sangre": tipo_sangre, "documento": documento, "activo": activo})
    print("  + Alumno registrado")

def buscar(data):
    print("\n> Buscar alumno")
    codigo = input("Código a buscar: ").strip()
    i = buscar_por_codigo(data, codigo)
    if i == -1:
        print("  * No encontrado")
    else:
        _mostrar_alumno(data[i])

def actualizar(data):
    print("\n> Actualizar alumno")
    codigo = input("Código a actualizar: ").strip()
    i = buscar_por_codigo(data, codigo)
    if i == -1:
        return print("  * No encontrado")
    alumno = data[i]
    print("  (Enter = mantener valor actual)")
    for campo in ["nombre","carrera","semestre","email","telefono","tipo_sangre","documento"]:
        nuevo = input(f"{campo.capitalize()} [{alumno[campo]}]: ").strip()
        if not nuevo: 
            continue
        if campo == "semestre" and (not nuevo.isdigit() or int(nuevo) < 1):
            print("  * Semestre inválido"); continue
        if campo == "email" and "@" not in nuevo:
            print("  * Email inválido"); continue
        if campo == "telefono" and (not nuevo.isdigit() or len(nuevo) < 7):
            print("  * Teléfono inválido"); continue
        if campo == "tipo_sangre" and nuevo.upper() not in TIPOS_SANGRE:
            print("  * Tipo de sangre inválido"); continue
        if campo == "documento" and (not nuevo.isdigit() or len(nuevo) < 6):
            print("  * Documento inválido"); continue
        alumno[campo] = int(nuevo) if campo == "semestre" else nuevo.upper() if campo=="tipo_sangre" else nuevo
    act = input(f"Activo (s/n) [{'s' if alumno['activo'] else 'n'}]: ").strip().lower()
    if act in ("s","n"): alumno["activo"] = (act=="s")
    print("  + Alumno actualizado")

def dar_de_baja(data):
    print("\n> Dar de baja")
    codigo = input("Código a dar de baja: ").strip()
    i = buscar_por_codigo(data, codigo)
    if i == -1:
        print("  * No encontrado")
    else:
        data[i]["activo"] = False
        print("  + Baja exitosa")

def listar(data):
    print("\n> Lista de alumnos")
    if not data:
        return print("  (vacía)")
    for a in data:
        _mostrar_alumno(a)

# ====== Reporte extra ======
def reporte(data):
    print("\n> Reporte de alumnos")
    op = input("¿Filtrar por semestre? (s/n): ").strip().lower()
    if op == "s":
        sem = _leer_validado("Semestre:", lambda x: x.isdigit() and int(x) >= 1,
                             "Debe ser número >=1", transformar=int)
        filtrados = [a for a in data if a["semestre"] == sem]
    else:
        filtrados = data
    if not filtrados:
        print("  (sin resultados)")
    else:
        for a in filtrados:
            _mostrar_alumno(a)

# ====== Utilidad para mostrar ======
def _mostrar_alumno(a):
    estado = "Activo" if a["activo"] else "Inactivo"
    print(f"[{a['codigo']}] {a['nombre']} - {a['carrera']} - Sem {a['semestre']} - "
          f"{a['email']} - Tel:{a['telefono']} - Sangre:{a['tipo_sangre']} - "
          f"Doc:{a['documento']} - {estado}")
