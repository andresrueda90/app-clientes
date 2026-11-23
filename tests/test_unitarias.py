# Pruebas unitarias de la API (no necesitan base de datos).
# Se ejecutan dentro del contenedor app: docker compose exec -T app python - < tests/test_unitarias.py
import sys
import unittest
 
sys.path.insert(0, "/app")
from app import app  # noqa: E402
 
 
class PruebasApi(unittest.TestCase):
    def setUp(self):
        self.cliente = app.test_client()
 
    def test_health_responde_ok(self):
        r = self.cliente.get("/health")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json(), {"status": "ok"})
 
    def test_post_sin_datos_devuelve_400(self):
        r = self.cliente.post("/clientes", json={})
        self.assertEqual(r.status_code, 400)
 
    def test_post_sin_apellidos_devuelve_400(self):
        r = self.cliente.post("/clientes", json={"identificacion": "123", "nombre": "Ana"})
        self.assertEqual(r.status_code, 400)
 
    def test_post_con_campos_vacios_devuelve_400(self):
        r = self.cliente.post("/clientes", json={"identificacion": " ", "nombre": " ", "apellidos": " "})
        self.assertEqual(r.status_code, 400)
 
 
if __name__ == "__main__":
    resultado = unittest.main(argv=["pruebas"], exit=False, verbosity=2).result
    sys.exit(0 if resultado.wasSuccessful() else 1)