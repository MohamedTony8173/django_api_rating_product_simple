from argparse import Action
from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Product, Category, Rating
from .serializers import (
    ProductSerializer,
    CategorySerializer,
    RatingSerializer,
    UserSerializer,
)
from rest_framework.decorators import action
from django.contrib.auth.models import User
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import (
    AllowAny,
    IsAdminUser,
    IsAuthenticated,
    IsAuthenticatedOrReadOnly,
)
from rest_framework.authtoken.models import Token


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)

    @action(methods=["post"], detail=True)
    def rate_product(self, request, pk):
        if "rate" in request.data:
            product = Product.objects.get(pk=pk)
            user = request.user
            rate = request.data["rate"]
            print(user)
            # user = User.objects.get(username=username)
            try:
                rating = Rating.objects.get(product=product.id, user=user.id)
                rating.rate = rate
                rating.save()
                serializer = RatingSerializer(rating, many=False)
                json = {"message": "Update success", "response": serializer.data}
                return Response(json, status=status.HTTP_400_BAD_REQUEST)
            except:
                rating = Rating.objects.create(product=product, user=user, rate=rate)
                serializer = RatingSerializer(rating, many=False)
                json = {"message": "Create success", "response": serializer.data}
                return Response(json, status=status.HTTP_201_CREATED)
        else:
            json = {
                "message": "rate not provided",
            }
            return Response(json, status=status.HTTP_400_BAD_REQUEST)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)


class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)

    def update(self, request, *args, **kwargs):
        response = {"message": "Invalid request to update"}
        return Response(response, status=status.HTTP_400_BAD_REQUEST)

    def create(self, request, *args, **kwargs):
        response = {"message": "Invalid request to create"}
        return Response(response, status=status.HTTP_400_BAD_REQUEST)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = (AllowAny,)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        token, created = Token.objects.get_or_create(user=serializer.instance)
        return Response(
            {
                "token": token.key,
            },
            status=status.HTTP_201_CREATED,
        )

    def list(self, request, *args, **kwargs):
        response = {"message": "you can not create"}
        return Response(response, status=status.HTTP_400_BAD_REQUEST)
