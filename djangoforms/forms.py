from django import forms
from djangoforms.models import Student

class StudentAddForm (forms.Form):

    name = forms.CharField(
                            max_length=100 ,
                            label= 'My Name' ,
                            widget= forms.TextInput(
                                attrs={
                                    'placeholder' : 'Please enter your Name',
                                    'id' : 'my_class' ,
                                    'class' : 'my_class'

                                }
                            ),
                            error_messages={
                                'required' : 'name is required'
                            }
    )  
    marks = forms.FloatField()
    roll_no = forms.IntegerField()

class StudentModelForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = "__all__"
        labels = {'name' : 'Name' , 'marks' : 'Marks'}
        widgets = {
            'name' : forms.TextInput(
                attrs={
                    "placeholder" : 'Please Enter Your Name' ,
                    'class' : 'my_class_for_css'
                }
            )
        }
        error_messages ={
            'name' :{
                'required': "Name is IMP"}
        }

        #fields = ['name' , 'marks' , 'roll_no']    

    