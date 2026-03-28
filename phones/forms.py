from django import forms
from .models import *

class PlatformForm(forms.ModelForm):
    class Meta:
        model = Platform
        fields = '__all__'


class PhonesForm(forms.ModelForm):
    class Meta:
        model = Phones
        fields = '__all__'

