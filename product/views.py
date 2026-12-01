from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Category, Product, Review
from .serializers import CategoryListSerializer, CategoryDetailSerializer, ProductListSerializer, ProductDetailSerializer, ReviewListSerializer, ReviewDetailSerializer, ReviewSerializer, ProductReviewSerializer, CategorySerializer
from django.db.models import Avg, Count
# Create your views here.

# HW 1
# @api_view(http_method_names=['GET', 'POST'])
# def category_list_api_view(request):
#     categories = Category.objects.all()
#     list_ = CategoryListSerializer(categories, many=True).data
#     return Response(
#         data=list_
#     )

@api_view(http_method_names=['GET', 'PUT', 'DELETE'])
def category_detail_api_view(request, id):
    try:
        category = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        data = CategoryDetailSerializer(category, many=False).data
        return Response(data=data)
    elif request.method == 'DELETE':
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    else:
        category.name = request.data.get('name')
        category.save()
        return Response(status=status.HTTP_201_CREATED, data=CategoryDetailSerializer(category).data)
        
@api_view(http_method_names=['GET', 'POST'])
def product_list_api_view(request):
    if request.method == 'GET':
        products = Product.objects.all()
        list_ = ProductListSerializer(products, many=True).data
        return Response(
            data=list_
        )
    elif request.method == 'POST':
        title = request.data.get('title')
        description = request.data.get('description')
        price = request.data.get('price')
        category_id = request.data.get('category_id')
        product = Product.objects.create(
            title=title, 
            description=description, 
            price=price, 
            category_id=category_id
        )
        return Response(status=status.HTTP_201_CREATED, data=ProductListSerializer(product).data)

@api_view(http_method_names=['GET', 'PUT', 'DELETE'])
def product_detail_api_view(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        data = ProductDetailSerializer(product, many=False).data
        return Response(data=data)
    elif request.method == 'DELETE':
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    else:
        product.title = request.data.get('title')
        product.description = request.data.get('description')
        product.price = request.data.get('price')
        product.category_id = request.data.get('category_id')
        product.save()
        return Response(status=status.HTTP_201_CREATED, data=ProductDetailSerializer(product).data)
    

@api_view(http_method_names=['GET', 'POST'])
def review_list_api_view(request):
    if request.method == 'GET':
        reviews = Review.objects.all()
        list_ = ReviewListSerializer(reviews, many=True).data
        return Response(
            data=list_
        )
    elif request.method == 'POST':
        text = request.data.get('text')
        stars = request.data.get('stars')
        product_id = request.data.get('product_id')
        review = Review.objects.create(
            text=text, 
            stars=stars, 
            product_id=product_id
        )
        return Response(status=status.HTTP_201_CREATED, data=ReviewListSerializer(review).data)

@api_view(http_method_names=['GET', 'PUT', 'DELETE'])
def review_detail_api_view(request, id):
    try:
        review = Review.objects.get(id=id)
    except Review.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        data = ReviewDetailSerializer(review, many=False).data
        return Response(data=data)
    elif request.method == 'DELETE':
        review.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    else:
        review.text = request.data.get('text')
        review.stars = request.data.get('stars')
        review.product_id = request.data.get('product_id')
        review.save()
        return Response(status=status.HTTP_201_CREATED, data=ReviewDetailSerializer(review).data)


# HW 2

@api_view(http_method_names=['GET', 'POST'])
def product_review_list_api_view(request):
    products = (Product.objects.annotate(rating=Avg('reviews__stars')).prefetch_related('reviews'))
    list_ = ProductReviewSerializer(products, many=True)

    return Response(
        list_.data
    )

@api_view(http_method_names=['GET', 'POST'])
def category_list_count_api_view(request):
    if request.method == 'GET':
        categories = Category.objects.annotate(product_count=Count('products'))
        list_ = CategorySerializer(categories, many=True)
        return Response(
            list_.data
        )
    elif request.method == 'POST':
        name = request.data.get('name')
        category = Category.objects.create(name=name)
        category = Category.objects.annotate(product_count=Count('products')).get(pk=category.pk)
        return Response(status=status.HTTP_201_CREATED, data=CategorySerializer(category).data)