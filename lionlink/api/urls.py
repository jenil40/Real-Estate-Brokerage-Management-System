from django.urls import include, path
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register("transactions", views.TransactionViewSet, basename="transaction")

urlpatterns = [
    path("health", views.HealthView.as_view()),
    path("public/pages", views.PublicPagesView.as_view()),
    path("enquiries/", views.EnquiryCreateView.as_view()),
    path("", include(router.urls)),
]
