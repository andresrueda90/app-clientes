# Changelog

Todos los cambios importantes de **app-clientes** se documentan en este archivo.

El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el proyecto usa [Versionado Semántico](https://semver.org/lang/es/).

## [Unreleased]

## [1.3.0] - 2026-12-08 (Entrega 3)

### Added
- Segundo servicio de CI en la nube: CircleCI con `.circleci/config.yml` (construcción, pruebas unitarias, pruebas de integración y limpieza en cada push). Corre sobre el fork `Demmon5/app-clientes`.
- Publicación de la imagen de la app en Docker Hub desde CircleCI cuando el build pasa en `main` o en un tag `vX.Y.Z`.
- Versiones etiquetadas con versionado semántico (`v1.0.0` a `v1.3.0`).

### Changed
- `CHANGELOG.md` reorganizado por versiones en lugar de una sola sección `[Unreleased]`.

## [1.2.0] - 2026-12-06

### Added
- Pruebas de integración en `tests/test_integracion.py` (la API contra PostgreSQL real) (`af4ad0c`).
- Etapa "Pruebas de integración" en el `Jenkinsfile`.
- Trabajo con rama `feat/add-test-integration` y pull requests #1 y #2, que también disparan GitHub Actions.

### Fixed
- Corrección de las pruebas de integración para que pasen en el pipeline (`94e2a36`).

## [1.1.0] - 2026-11-22 (Entrega 2)

### Added
- `Jenkinsfile` declarativo con etapas Checkout, Build y Test, y bloque `post` que limpia el entorno (`bea14b5`, `87e6719`, `b054390`).
- Carpeta `jenkins/` con Dockerfile, `plugins.txt` y `docker-compose.yml` para levantar Jenkins en un contenedor.
- Pruebas unitarias en `tests/test_unitarias.py`.
- Disparo automático con Poll SCM cada 2 minutos.

### Fixed
- Prueba de falla provocada (`DB_HOST: database`, `ddbaa35`) y su corrección (`e59ad87`).

## [1.0.0] - 2026-11-09 (Entrega 1)

### Added
- Aplicación de clientes en Flask con Gunicorn (`60aeda8`).
- Base de datos PostgreSQL con script `init.sql` (`6e093f3`).
- `docker-compose.yml` con los servicios `db` y `app`, red `red_app`, volumen `datos_db` y healthcheck (`e2694a2`).
- `.gitignore`, `.dockerignore` y `.env.example` (`2ec9612`).
- `README.md` (`4eb3ae0`).
- Primer flujo de GitHub Actions en `.github/workflows/ci.yml` (`263fa41`).

### Changed
- Ajustes del flujo de GitHub Actions: secrets de PostgreSQL (`f961004`, `9f13e05`).
- Ajuste de `docker-compose.yml` (`3930e4c`).

[Unreleased]: https://github.com/andresrueda90/app-clientes/compare/v1.3.0...HEAD
[1.3.0]: https://github.com/andresrueda90/app-clientes/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/andresrueda90/app-clientes/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/andresrueda90/app-clientes/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/andresrueda90/app-clientes/releases/tag/v1.0.0
