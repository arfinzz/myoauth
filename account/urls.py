from django.urls import path
from account.views import  UserLoginView, UserProfileView
urlpatterns = [
    path('login/', UserLoginView.as_view(), name='login'),
    path('profile/', UserProfileView.as_view(), name='profile'),

]