from django.urls import path
from .views import BrandListCreateView, BrandDetailView, AutomobileListCreateView, AutomobileDetailView


urlpatterns = [
    path('brands/', BrandListCreateView.as_view()),
    path('brands/<int:id>/', BrandDetailView.as_view()),

    path('automobiles/', AutomobileListCreateView.as_view()),
    path('automobiles/<int:id>/', AutomobileDetailView.as_view()),
]