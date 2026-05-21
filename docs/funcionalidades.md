# Funcionalidades del Sistema

## Sistema de Autenticación

Este proyecto cuenta con:

- Registro de usuarios
- Inicio de sesión
- Cifrado de contraseñas mediante SHA256

## Gestión de roles

Existen dos roles

### Profesor

Puede hacer:

- Registrar notas
- Modificar calificaciones
- Gestionar estudiantes

### Estudiante

Puede hacer:

- Consulatar notas
- Descargar boletines en PDF
- Ver material de estudio
- Consulatar eventos

## Exportación a PDF

El sistema genera boletines académicos en formato ``PDF`` utilizando ``ReportLab.``
