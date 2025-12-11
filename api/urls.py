from django.urls import path
from . import views

urlpatterns = [
    path("products/", views.ProductListApiView.as_view()),
    path("products/create", views.ProductCreateApiView.as_view()),
    path("products/list-create", views.PrductListCreateApiView.as_view()),
    path("products/info", views.ProductInfoApiView.as_view()),
    path("products/<int:product_id>", views.ProductDetailsApiView.as_view()),
    path("orders/", views.OrderListApiView.as_view()),
    path("orders/user/", views.UserOrderListApiView.as_view()),
]
