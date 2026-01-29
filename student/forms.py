from django import forms
from .models import Student, Course
from django.contrib.auth.models import User

class CourseForm(forms.ModelForm):
    class Meta:
        model=Course
        fields = ['name','description']

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name','roll_number','email','course','date_of_birth','address']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'})
        }



class signupForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','email','password']

class loginForm(forms.Form):
    username=forms.CharField(max_length=25)
    password=forms.CharField(widget=forms.PasswordInput)


# reset passoword
class ResetPasswordForm(forms.Form):
    username = forms.CharField(max_length=150, label='Username')
    password = forms.CharField(widget=forms.PasswordInput, label='New Password')
    confirm_password = forms.CharField(widget=forms.PasswordInput, label='Confirm Password')

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        if password != confirm_password:
            raise forms.ValidationError("Password and Confirm Password do not match.")
        return cleaned_data
