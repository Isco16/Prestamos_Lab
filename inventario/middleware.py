from django.db import DatabaseError, OperationalError
from django.shortcuts import render


class DatabaseErrorMiddleware:
    """Captura errores de base de datos y muestra una página amigable.

    Se usa para evitar que la experiencia de usuario termine en una pantalla de error
    genérica cuando la base de datos no está disponible.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            return self.get_response(request)
        except (DatabaseError, OperationalError):
            return render(request, 'errors/database_error.html', status=500)
