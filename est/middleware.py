# core/middleware.py
from django.db import connection
from django.utils.deprecation import MiddlewareMixin

class SetAppUserSQLVarMiddleware(MiddlewareMixin):
    def process_request(self, request):
        # Si no está autenticado, limpia la variable para no heredar de otra conexión
        username = request.user.username if request.user.is_authenticated else None

        # Solo aplica para MySQL/MariaDB
        if connection.vendor == "mysql":
            with connection.cursor() as cursor:
                if username:
                    cursor.execute("SET @app_username = %s", [username])
                else:
                    cursor.execute("SET @app_username = NULL")
