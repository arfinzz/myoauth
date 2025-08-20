from django.shortcuts import render, redirect
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import LoginData
import requests
import random

def generate_random_6_digit():
    return random.randint(100000, 999999)
# Create your views here.

def login(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']
        r=requests.post('http://127.0.0.1:8001/api/user/login/', data={'user_id':username, 'password':password})
        if 'token' in r.json():
            code=generate_random_6_digit()
            token=r.json()['token']['access']
            b=LoginData(code=code,token=token)
            b.save()
            print('redirecting')
            return redirect(f'http://127.0.0.1:3000/login?code={code}')
        #token=r.json()['token']['access']
        #b=LoginData(code='nnsad',token=token)
        #b.save()
        return render(request, 'login.html')
    else:    
        return render(request, 'login.html')


class GetTokenView(APIView):
    def post(self, request, format=None):
            code=request.data['code']
            print("code")
            print(code)
            b=LoginData.objects.get(pk=code)
            if b is not None:
                print('sendinf token')
                return Response({'access_token':b.token}, status=status.HTTP_200_OK)
        
            return Response({'error':"Not found"}, status=status.HTTP_404_NOT_FOUND)


class GetData(APIView):
    def post(self, request, format=None):
            token=request.data['access_token']
            url = 'http://127.0.0.1:8001/api/user/profile/'
            headers = {'Accept': 'application/json' , 'Authorization': f'Bearer {token}'}
            r=requests.get(url,  headers=headers)
            errors=r.json().get('errors')
            if errors is not None:
                return Response({'error':"Not found"}, status=status.HTTP_404_NOT_FOUND)
            return Response(r.json(), status=status.HTTP_200_OK)
