from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from ninja import NinjaAPI

from usuarios.api_usuarios import cliente_router, auth_router, redefinir_router
from servicos.api_servicos import servico_router, solicitar_router
from candidaturas.api_candidatura import candidatura_router

api = NinjaAPI()

api.add_router("/clientes/", cliente_router)
api.add_router("/auth/", auth_router)
api.add_router("/redefinir/", redefinir_router)

api.add_router("/servicos/", servico_router)
api.add_router("/solicitar/", solicitar_router)

api.add_router("/candidaturas/", candidatura_router)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', api.urls)
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)