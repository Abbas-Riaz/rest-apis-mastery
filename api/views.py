from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Product, Order, OrderItem
from api.serializers import ProductSerializer, OrderSerializer, ProductInfoSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Max
from rest_framework import generics
from rest_framework.permissions import (
    IsAuthenticated,
    IsAdminUser,
    AllowAny,
)

from rest_framework.views import APIView


class PrductListCreateApiView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_permissions(self):
        self.permission_classes = [AllowAny]
        if self.request.method == "POST":
            self.permission_classes = [IsAdminUser]
        return super().get_permissions()


class ProductListApiView(generics.ListAPIView):

    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductCreateApiView(generics.CreateAPIView):
    model = Product
    serializer_class = ProductSerializer

    def create(self, request, *args, **kwargs):
        print(request.data)
        return super().create(request, *args, **kwargs)


class ProductDetailsApiView(generics.RetrieveAPIView):

    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_url_kwarg = "product_id"


class OrderListApiView(generics.ListAPIView):

    queryset = Order.objects.prefetch_related("items__product")
    serializer_class = OrderSerializer


class UserOrderListApiView(generics.ListAPIView):
    queryset = Order.objects.prefetch_related("items__product")
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user
        return qs.filter(user=user)


class ProductInfoApiView(APIView):

    def get(self, request):
        products = Product.objects.all()

        serializer = ProductInfoSerializer(
            {
                "products": products,
                "count": len(products),
                "max_price": products.aggregate(max_price=Max("price"))["max_price"],
            },
        )

        return Response(serializer.data)


# @api_view(["GET", "POST"])
# def product_list(request):

#     products = Product.objects.all()
#     """we serialize the data and return json response throgh the serializers we build"""
#     serializer = ProductSerializer(products, many=True)
#     # return JsonResponse({"data": serializer.data})

#     return Response(serializer.data)


# @api_view(["GET"])
# def product_detail(request, pk):

#     product = get_object_or_404(Product, id=pk)
#     """we serialize the data and return json response throgh the serializers we build"""
#     serializer = ProductSerializer(product)
#     # return JsonResponse({"data": serializer.data})

#     return Response(serializer.data)


# @api_view(["GET"])
# def order_list(request):

#     orders = Order.objects.prefetch_related("items__product")
#     """we serialize the data and return json response throgh the serializers we build"""
#     serializer = OrderSerializer(orders, many=True)

#     # return JsonResponse({"data": serializer.data})

#     return Response(serializer.data)


# class ProductInfoApiView(generics.RetrieveAPIView):

#     queryset = Product.objects.all()
#     serializer_class = ProductInfoSerializer
#     lookup_url_kwarg =
