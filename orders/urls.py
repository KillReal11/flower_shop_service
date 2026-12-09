from django.urls import path

from . import views

urlpatterns = [
    path("order/<int:bouquet_id>/", views.create_order, name="create_order"),
    path("order/payment/<int:order_id>/", views.order_payment, name="order_payment"),
]
