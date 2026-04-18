from django.urls import path, include
from rest_framework.routers import DefaultRouter
from product_recommendation.views import RecommendationViewSet

router = DefaultRouter()
# Standard RESTful resource for customers
router.register(r'customers', RecommendationViewSet, basename='recommendation')

urlpatterns = [
    # Explicitly mapping top-level utility endpoints for clean URLs
    path('health/', RecommendationViewSet.as_view({'get': 'health'})),
    path('seed-data/', RecommendationViewSet.as_view({'post': 'seed'})),
    path('analytics/top-products/', RecommendationViewSet.as_view({'get': 'top_products'})),
    
    # Customer resources: /customers/{id}/, /customers/{id}/recommendations/, etc.
    path('', include(router.urls)),
]
