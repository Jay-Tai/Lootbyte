import os
import sys

from django.conf import settings
from django.core.management import execute_from_command_line
from django.core.wsgi import get_wsgi_application
from django.http import HttpResponse
from django.urls import path


def home(request):
    return HttpResponse("Django is running.")


urlpatterns = [path("", home)]

debug = os.environ.get("DJANGO_DEBUG", "true").lower() in {"1", "true", "yes"}
secret_key = os.environ.get("DJANGO_SECRET_KEY")
if not secret_key:
    if not debug:
        raise RuntimeError("Set DJANGO_SECRET_KEY when DEBUG is disabled.")
    secret_key = "local-development-only"

allowed_hosts = [
    host.strip()
    for host in os.environ.get("ALLOWED_HOSTS", "").split(",")
    if host.strip()
]
if not allowed_hosts:
    render_hostname = os.environ.get("RENDER_EXTERNAL_HOSTNAME")
    allowed_hosts = [render_hostname] if render_hostname else ["localhost", "127.0.0.1"]

settings.configure(
    DEBUG=debug,
    SECRET_KEY=secret_key,
    ALLOWED_HOSTS=allowed_hosts,
    ROOT_URLCONF=__name__,
    INSTALLED_APPS=[],
    MIDDLEWARE=["django.middleware.security.SecurityMiddleware"],
    SECURE_PROXY_SSL_HEADER=("HTTP_X_FORWARDED_PROTO", "https"),
    SECURE_SSL_REDIRECT=not debug,
)

application = get_wsgi_application()


if __name__ == "__main__":
    if len(sys.argv) == 1:
        sys.argv.append("runserver")
    execute_from_command_line(sys.argv)
