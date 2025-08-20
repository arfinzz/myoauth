from django.urls import path
from oauth.views import GetTokenView, GetData
from . import views

urlpatterns = [
    path('login/', views.login),
    path('token/', GetTokenView.as_view()),
    path('data/', GetData.as_view()),
]
