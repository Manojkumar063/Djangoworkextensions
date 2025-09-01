from django.urls import path
from . import views

urlpatterns = [
    path("account/", include("account.urls"))

]
