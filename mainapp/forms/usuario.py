from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django import forms
from django.contrib.auth.models import Group

class CreateUserForm(UserCreationForm):
    group = forms.ModelChoiceField(queryset=Group.objects.all(), required=True)

    class Meta:
        model = get_user_model()
        fields = ["username", "first_name", "last_name", "email"] # You can customize the fields here

class UpdateUserForm(forms.ModelForm):
    pwd = forms.CharField(label='Password')
    group = forms.ModelChoiceField(queryset=Group.objects.all(), required=True)

    class Meta:
        model = get_user_model()
        fields = ["username", "first_name", "last_name", "email", "pwd"] # You can customize the fields here