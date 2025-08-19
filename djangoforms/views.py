from django.shortcuts import render
from djangoforms.forms import StudentAddForm , StudentModelForm 
from django.views import View
from django.http import HttpResponse
from djangoforms.models import Student
from django.contrib.auth.forms import UserCreationForm

class StudentRegisterView(View):
    def get(self ,request, *args, **kwargs):
        print(f"GET :{request.GET}")
        form = StudentAddForm()
        context = {
            'form':  form
        }
        return render(request , "add.html" , context)
    
    def post( self , request , *args , **kwargs):

        form = StudentAddForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data.get('name')
            marks = form.cleaned_data.get('marks')
            roll_no = form.cleaned_data.get('roll_no')

            obj = Student.objects.create(name=name , marks=marks , roll_no=roll_no)
        
            print(obj)

        return HttpResponse("Data saved to database")
    
class StudentAddView(View):

    def get(self , request , *args , **kwargs):
        form = StudentModelForm()
        context ={
            'form' :form
        }
        return render(request , "studentregister.html" , context)
    
    def post(self , request , *args , **kwargs):

        form = StudentModelForm( request.POST)

        if form.is_valid():
            obj = form.save(commit=False) # unsaved model object
            obj.marks = obj.marks +5 # model object modification
            obj.save() # saved model object to db

        return HttpResponse("Student Register using modelform")

class UserRegistrationView(View):

    def get(self , request , *args , **kwargs):
        form = UserCreationForm()
        context = {
            'form': form
        }
        return render(request , 'register.html' ,context)

    def post(self , request , *args , **kwargs):
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
        return HttpResponse("User registed Successfully")  

def home_view(request):
    return render(request , "registration/home.html")              
        

