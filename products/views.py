from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Product
from .pagination import CustomPagination
from .serializer import ProductsSerializer
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

# Create your views here.

class ProductListCreateAPIView(APIView):

    def get(self, request):
        posts = Product.objects.all()
        serializer = ProductsSerializer(posts, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ProductsSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return None

    def get(self, request, pk):
        post = self.get_object(pk)

        if not post:
            return Response({"error": "Post topilmadi"}, status=404)

        serializer = ProductsSerializer(post)
        return Response(serializer.data)

    def put(self, request, pk):
        post = self.get_object(pk)

        if not post:
            return Response({"error": "Post topilmadi"}, status=404)

        serializer = ProductsSerializer(post, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        post = self.get_object(pk)

        if not post:
            return Response({"error": "Post topilmadi"}, status=404)

        post.delete()
        return Response({"message": "Post o‘chirildi"}, status=204)

class ProductsViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductsSerializer
    filter_backends = [DjangoFilterBackend], [filters.OrderingFilter]
    pagination_class = CustomPagination

    search_fields = [
        'name',
        'description',
        'category'
    ]
    filterset_fields = [
        'name',
        'category',
        'price'
    ]
    ordering_fields = [
        'name',
        'price',
        'created_at'
    ]
    ordering = ['name']
