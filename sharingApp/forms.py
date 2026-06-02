from django import forms

class SampleForm(forms.Form):
    name = forms.CharField(min_length=3,max_length=8,required=False)
    password = forms.CharField(max_length=20, widget=forms.PasswordInput())
    email = forms.EmailField(min_length=10,widget=forms.EmailInput())
    isAdmin = forms.BooleanField(initial="admin")
    date = forms.DateTimeField()
    gender = forms.ChoiceField(choices=[("female","Female"),("male","Male"),("others","Others")],widget=forms.RadioSelect())
    days = forms.ChoiceField(choices=[("monday","Monday"),("tuesday","Tuesday"),('wednesday',"Wednesday")])
    hobbies = forms.MultipleChoiceField(choices=[("sleeping","S"),("Gaming","G"),("listening Music","M")])
    files = forms.FileField()
    image = forms.ImageField()
    description = forms.CharField(widget=forms.Textarea(), initial="hello.....")
    age = forms.IntegerField()

