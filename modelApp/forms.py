from django import forms
from .models import PassangerModel

class PassangerForm(forms.ModelForm):
    class Meta:
        model = PassangerModel
        fields = "__all__"