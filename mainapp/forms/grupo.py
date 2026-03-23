from django.forms import ModelForm
from django.contrib.auth.models import Group

class GrupoForm(ModelForm):
    class Meta:
        model = Group
        fields = ["name"]