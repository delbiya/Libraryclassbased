from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import render, redirect



# Create your views here.
# def home(request):
#     return HttpResponse("Home Page")
# def addbooks(request):
#     return HttpResponse("Addbooks Page")
# def viewbooks(request):
#     return HttpResponse("Viewbooks Page")

# def home(request):
#     # Arun,25
#     context = {'name':'Arun','age':25}
#     return render(request, 'home.html',context)

from django.views import View
class Home(View):
    def get(self, request):
        return render(request, 'home.html')


from books.forms import AddBookForm
from books.models import AddBook

# def addbooks(request):
#     if request.method == "GET":
#         form_instance = AddBookForm()
#         context ={'form':form_instance}
#         return render(request, 'addbooks.html',context)
#     if (request.method == "POST"):
#         # print(request.POST)
#         # print(request.FILES)
#         form_instance= AddBookForm(request.POST, request.FILES)
#         # context = {'form':form_instance}
#         if (form_instance.is_valid()):
#             # data = form_instance.cleaned_data
#             # b=AddBook.objects.create(**data)
#             # b.save()
#             form_instance.save()
#             return redirect('books:viewbooks')

class Addbooks(View):
    def get(self, request):
        form_instance = AddBookForm()
        context ={'form':form_instance}
        return render(request, 'addbooks.html',context)
    def post(self, request):
        form_instance = AddBookForm(request.POST, request.FILES)
        if (form_instance.is_valid()):
            form_instance.save()
            return redirect('books:viewbooks')

# def viewbooks(request):
#     b=AddBook.objects.all()
#     print(b)
#     context={'books':b}
#     return render(request, 'viewbooks.html',context)

class Viewbooks(View):
    def get(self, request):
        b = AddBook.objects.all()
        print(b)
        context={'books':b}
        return render(request, 'viewbooks.html',context)

# def detail(request,i):
#     if request.method == "GET":
#         # print(i)
#         b=AddBook.objects.get(id=i)
#         context={'books':b}
#         return render(request, 'schooldetail.html',context)

class Detail(View,):
    def get(self, request,i):
        b = AddBook.objects.get(id=i)
        context={'books':b}
        return render(request, 'schooldetail.html',context)

# def delete(request,i):
#     if request.method == "GET":
#         b=AddBook.objects.get(id=i)
#         b.delete()
#         return redirect('books:viewbooks')

class Delete(View):
    def get(self, request,i):
        b = AddBook.objects.get(id=i)
        b.delete()
        return redirect('books:viewbooks')

# def edit(request,i):
#     if request.method == "GET":
#         b=AddBook.objects.get(id=i)
#         form_instance = AddBookForm(instance=b)
#         context = {'form': form_instance}
#         return render(request, 'addstock.html',context)
#     if (request.method == "POST"):
#         b=AddBook.objects.get(id=i)
#         form_instance= AddBookForm(request.POST, request.FILES,instance=b)
#         if (form_instance.is_valid()):
#             form_instance.save()
#             return redirect('books:viewbooks')

class Edit(View):
    def get(self, request,i):
        b = AddBook.objects.get(id=i)
        form_instance = AddBookForm(instance=b)
        context = {'form': form_instance}
        return render(request, 'addstock.html',context)
    def post(self, request,i):
        b = AddBook.objects.get(id=i)
        form_instance= AddBookForm(request.POST, request.FILES,instance=b)
        if (form_instance.is_valid()):
            form_instance.save()
            return redirect('books:viewbooks')

from django.db.models import Q
# def search(request):
#     if request.method == "GET":
#         query = request.GET.get('q')
#         print(query)
#         if query:
#             b =AddBook.objects.filter(Q(title__icontains=query) | Q(author__icontains=query) | Q(price__icontains=query) | Q(language__icontains=query))
#             context = {'books':b}
#             # filter
#             # Djangolookups
#             # Qobjects
#             return render(request, 'search.html',context)

class Search(View):
    def get(self, request):
        query = request.GET.get('q')
        print(query)
        if query:
            b =AddBook.objects.filter(Q(title__icontains=query) | Q(author__icontains=query) | Q(price__icontains=query) | Q(language__icontains=query))
            context = {'books':b}
            return render(request, 'search.html',context)
