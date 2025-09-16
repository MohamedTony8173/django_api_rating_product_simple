from django.urls import path,include
from .views import ProductViewSet, CategoryViewSet, RatingViewSet,UserViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('products', ProductViewSet)
router.register('categories', CategoryViewSet)
router.register('ratings', RatingViewSet)
router.register('users', UserViewSet)

urlpatterns = router.urls

urlpatterns = [
    path('', include(router.urls))
]
