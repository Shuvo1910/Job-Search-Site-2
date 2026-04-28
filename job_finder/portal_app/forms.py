from typing import Any
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django import forms
from portal_app.models import *

class RegisterForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields = [
            'username',
            'display_name',
            'email',
            'user_type',
            'password1',
            'password2'
        ]
        
    def __init__(self, *args: Any, **kwargs):
        super().__init__(*args, **kwargs)
        
        for fields in self.fields.values():
            fields.widget.attrs.update({'class':'form-control'})
            
            
class LoginForm(AuthenticationForm):
    

    def __init__(self, *args: Any, **kwargs):
        super().__init__(*args, **kwargs)
        
        for fields in self.fields.values():
            fields.widget.attrs.update({'class':'form-control'})
            
class RecProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = RecruiterProfileModel
        fields = '__all__'
        exclude = ['recruiter']
        
    def __init__(self, *args: Any, **kwargs):
        super().__init__(*args, **kwargs)
        
        for fields in self.fields.values():
            fields.widget.attrs.update({'class':'form-control'})
            
            
class SeekProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = SeekerProfileModel
        fields = '__all__'
        exclude = ['seeker', 'phone']
        
    def __init__(self, *args: Any, **kwargs):
        super().__init__(*args, **kwargs)
        
        for fields in self.fields.values():
            fields.widget.attrs.update({'class':'form-control'})
            
            
class JobPostForm(forms.ModelForm):
    class Meta:
        model = JobPostModel
        fields = '__all__'
        exclude = ['posted_by', 'created_at']
        
        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'})
        }
        
    def __init__(self, *args: Any, **kwargs):
        super().__init__(*args, **kwargs)
        
        for fields in self.fields.values():
            fields.widget.attrs.update({'class':'form-control'})
            
class AppliedJobForm(forms.ModelForm):
    class Meta:
        model = ApplyJobModel
        fields = ['resume']
        
    def __init__(self, *args: Any, **kwargs):
        super().__init__(*args, **kwargs)
        
        for fields in self.fields.values():
            fields.widget.attrs.update({'class':'form-control'})    