from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("apps.users.urls")),
    path("api/", include("apps.instruments.urls")),
    path("api/", include("apps.cart.urls")),
    path("api/", include("apps.orders.urls")),
]
