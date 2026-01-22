from django.contrib.auth import authenticate
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.views import View


from django.views import View
from django.contrib.auth.forms import UserCreationForm
from .forms import SignupForm


class Register(View):
    def get(self, request):
        form_instance = SignupForm()
        context={'form':form_instance}
        return render(request, 'register.html', context)
    def post(self, request):
        form_instance = SignupForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('users:userlogin')
        context = {'form': form_instance}
        return render(request, 'register.html', context)

from users.forms import LoginForm
from django.contrib.auth import login,authenticate,logout
from django.contrib import messages
class UserLogin(View):
    def get(self, request):
        form_instance = LoginForm()
        context={'form':form_instance}
        return render(request, 'userlogin.html',context)
    def post(self, request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request,user)
                return redirect('books:home')
            else:
                messages.error(request,'Invalid user credentials')
                return redirect('users:userlogin')
class UserLogout(View):
    def get(self, request):
        logout(request)
        return redirect('users:userlogin')