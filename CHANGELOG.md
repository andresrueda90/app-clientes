# Changelog

Todos los cambios importantes de **app-clientes** se documentan en este archivo.

El formato sigue las recomendaciones de [Keep a Changelog](https://keepachangelog.com/es/1.1.0/)
y el proyecto utiliza [Versionado Semántico](https://semver.org/lang/es/).

## [Unreleased]

### Added
- Creación de la aplicación de gestión de clientes utilizando Flask.
- Configuración inicial de PostgreSQL y archivos de inicialización de la base de datos.
- Incorporación de Docker Compose para levantar los contenedores de la aplicación y la base de datos.
- Incorporación de `.gitignore` y `.dockerignore` para excluir archivos del control de versiones y del contexto de construcción de Docker.
- Creación de `.env.example` como plantilla de las variables de entorno necesarias.
- Documentación inicial del proyecto en `README.md`.
- Configuración inicial del proceso de integración continua.
- Incorporación de `Jenkinsfile` y configuración de Jenkins para automatizar el proceso de construcción y pruebas.
- Incorporación de pruebas de integración para validar el funcionamiento conjunto de los componentes de la aplicación.

### Changed
- Ajustes en la configuración del proceso de integración continua.
- Actualización de `docker-compose.yml` para adaptar la configuración de los servicios.
- Mejoras en la configuración del pipeline de Jenkins a partir de las ejecuciones realizadas.

### Fixed
- Corrección de las pruebas de integración para conseguir una ejecución satisfactoria.
- Ajustes en la configuración de Jenkins después de identificar ejecuciones fallidas.

---

## Historial de desarrollo

Los cambios anteriores se consolidaron a partir del historial de Git disponible hasta el 6 de diciembre de 2026.

| Fecha | Commits relacionados | Etapa |
|---|---|---|
| 2026-11-09 | `60aeda8`, `2ec9612`, `6e093f3`, `e2694a2`, `4eb3ae0` | Aplicación Flask, configuración de entorno, base de datos, Docker Compose y README |
| 2026-11-09 | `263fa41`, `f961004`, `9f13e05` | Incorporación y ajustes de integración continua |
| 2026-11-09 | `3930e4c` | Actualización de Docker Compose |
| 2026-11-22 | `bea14b5`, `87e6719`, `b054390` | Configuración de Jenkins |
| 2026-11-22 | `ddbaa35`, `e59ad87` | Ajustes del pipeline a partir de ejecuciones fallidas y satisfactorias |
| 2026-12-06 | `af4ad0c`, `94e2a36` | Incorporación y corrección de pruebas de integración |


## Categorías utilizadas

- `Added`: funcionalidades nuevas.
- `Changed`: modificaciones en funcionalidades o configuraciones existentes.
- `Deprecated`: funcionalidades que se marcarán para retirar.
- `Removed`: funcionalidades eliminadas.
- `Fixed`: correcciones de errores.
- `Security`: correcciones relacionadas con seguridad.