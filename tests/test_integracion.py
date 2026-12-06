# Pruebas de integración: la API de Flask contra la base de datos PostgreSQL real.
# Necesitan los dos contenedores arriba (docker compose up -d --wait).
# Se ejecutan dentro del contenedor app:
#   docker compose exec -T app python - < tests/test_integracion.py
import sys
import unittest
import uuid

sys.path.insert(0, "/app")
from app import app, get_conn  # noqa: E402


def identificacion_unica():
    """Identificación de 10 dígitos que no choca con datos existentes."""
    return str(uuid.uuid4().int)[:10]


def consultar(sql, params=()):
    """Consulta directa a PostgreSQL, sin pasar por la API."""
    conn = get_conn(retries=3, delay=1)
    try:
        with conn, conn.cursor() as cur:
            cur.execute(sql, params)
            return cur.fetchall()
    finally:
        conn.close()


class PruebasIntegracion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cliente = app.test_client()
        cls.identificaciones = []  # lo que creen las pruebas, para limpiarlo al final

    @classmethod
    def tearDownClass(cls):
        if not cls.identificaciones:
            return
        conn = get_conn(retries=3, delay=1)
        try:
            with conn, conn.cursor() as cur:
                cur.execute(
                    "DELETE FROM clientes WHERE identificacion = ANY(%s)",
                    (cls.identificaciones,),
                )
        finally:
            conn.close()

    def crear(self, nombre="Ana", apellidos="Gomez"):
        """POST /clientes con una identificación nueva; devuelve (respuesta, identificacion)."""
        ident = identificacion_unica()
        self.identificaciones.append(ident)
        r = self.cliente.post(
            "/clientes",
            json={"identificacion": ident, "nombre": nombre, "apellidos": apellidos},
        )
        return r, ident

    # Paso 1: si DB_HOST es incorrecto, esta prueba es la primera en fallar
    def test_01_app_se_conecta_a_db_por_nombre_de_servicio(self):
        filas = consultar("SELECT 1")
        self.assertEqual(filas, [(1,)])

    def test_02_tabla_clientes_existe(self):
        # La crea init.sql al arrancar la base de datos por primera vez
        filas = consultar("SELECT to_regclass('public.clientes')")
        self.assertIsNotNone(filas[0][0])

    def test_03_crear_cliente_devuelve_201_con_id(self):
        r, ident = self.crear()
        self.assertEqual(r.status_code, 201)
        cuerpo = r.get_json()
        self.assertIsInstance(cuerpo["id"], int)
        self.assertEqual(cuerpo["identificacion"], ident)

    def test_04_cliente_creado_queda_guardado_en_la_base_de_datos(self):
        r, ident = self.crear(nombre="Luis", apellidos="Perez")
        filas = consultar(
            "SELECT id, nombre, apellidos FROM clientes WHERE identificacion = %s",
            (ident,),
        )
        self.assertEqual(len(filas), 1)
        self.assertEqual(filas[0], (r.get_json()["id"], "Luis", "Perez"))

    def test_05_cliente_creado_aparece_en_el_listado(self):
        r, ident = self.crear(nombre="Marta", apellidos="Rios")
        listado = self.cliente.get("/clientes")
        self.assertEqual(listado.status_code, 200)
        encontrados = [c for c in listado.get_json() if c["identificacion"] == ident]
        self.assertEqual(len(encontrados), 1)
        self.assertEqual(encontrados[0]["nombre"], "Marta")
        self.assertEqual(encontrados[0]["apellidos"], "Rios")
        self.assertEqual(encontrados[0]["id"], r.get_json()["id"])

    def test_06_post_recorta_espacios_antes_de_guardar(self):
        _, ident = self.crear(nombre="  Pedro  ", apellidos="  Diaz ")
        filas = consultar(
            "SELECT nombre, apellidos FROM clientes WHERE identificacion = %s",
            (ident,),
        )
        self.assertEqual(filas, [("Pedro", "Diaz")])

    def test_07_listado_viene_ordenado_por_id(self):
        self.crear()
        self.crear()
        ids = [c["id"] for c in self.cliente.get("/clientes").get_json()]
        self.assertEqual(ids, sorted(ids))

    def test_08_ids_nuevos_son_incrementales(self):
        r1, _ = self.crear()
        r2, _ = self.crear()
        self.assertGreater(r2.get_json()["id"], r1.get_json()["id"])

    def test_09_post_invalido_no_guarda_nada(self):
        antes = consultar("SELECT count(*) FROM clientes")[0][0]
        r = self.cliente.post("/clientes", json={"identificacion": "x", "nombre": "Ana"})
        despues = consultar("SELECT count(*) FROM clientes")[0][0]
        self.assertEqual(r.status_code, 400)
        self.assertEqual(antes, despues)


if __name__ == "__main__":
    resultado = unittest.main(argv=["integracion"], exit=False, verbosity=2).result
    sys.exit(0 if resultado.wasSuccessful() else 1)
