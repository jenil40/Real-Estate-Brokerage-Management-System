from django.urls import path
from . import views

app_name = "console"
urlpatterns = [
    path("", views.index, name="index"),
    path("enquiries/", views.enquiries, name="enquiries"),
    path("enquiries/<int:pk>/status/", views.enquiry_status, name="enquiry_status"),
    path("agents/", views.agents, name="agents"),
    path("agents/<int:pk>/status/", views.agent_status, name="agent_status"),
    path("transactions/", views.transactions, name="transactions"),
    path("transactions/<int:pk>/<str:action>/", views.transaction_action, name="transaction_action"),
]
