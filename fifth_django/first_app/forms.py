from django import forms
from django.core import validators

# widgets = field to html input

class contactForm(forms.Form):
    name = forms.CharField(label='Username', help_text="Text must be within 70 characters", required=False, disabled=False, widget=forms.Textarea(attrs={'placeholder' : 'Enter your Name'}))
    # file = forms.FileField()
    email = forms.EmailField()
    # age = forms.IntegerField()
    # weight = forms.FloatField()
    # balance = forms.DecimalField()
    age = forms.CharField(widget=forms.NumberInput)
    check = forms.BooleanField()
    birthday = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    appointment = forms.DateTimeField(widget=forms.DateInput(attrs={'type': 'datetime-local'}))
    CHOICES = [('Small', 'Small'), ('Medium', 'Medium'), ('Large', 'Large')]
    size = forms.ChoiceField(choices=CHOICES, widget=forms.RadioSelect)
    PIZZA = [('Pepperoni', 'Pepperoni'), ('Mushroom', 'Mushroom'), ('Beef', 'Beef')]
    pizza = forms.MultipleChoiceField(choices=PIZZA, widget=forms.CheckboxSelectMultiple)

# class StudentData(forms.Form):
#     name = forms.CharField(widget=forms.TextInput)
#     email = forms.CharField(widget=forms.EmailInput)
    # def clean_name(self):
    #     valname = self.cleaned_data['name']
    #     if len(valname) < 10:
    #         raise forms.ValidationError("Enter a name with at least 10 characters")
    #     return valname
    # def clean_email(self):
    #     valemail = self.cleaned_data['email']
    #     if '.com' not in valemail:
    #         raise forms.ValidationError("Your email must contain .com")
    #     return valemail
    # def clean(self):
    #     cleaned_data = super().clean()
    #     valname = self.cleaned_data['name']
    #     valemail = self.cleaned_data['email']
    #     if len(valname) < 10:
    #         raise forms.ValidationError("Enter a name with at least 10 characters")
    #     if '.com' not in valemail:
    #         raise forms.ValidationError("Your email must contain .com")

def len_check(value):
    if len(value) < 10:
        raise forms.ValidationError("Enter a value at least 10 characters")

class StudentData(forms.Form):
    name = forms.CharField(widget=forms.TextInput, validators=[validators.MaxLengthValidator(10, message='Enter a name with at most 10 characters')])
    text = forms.CharField(widget=forms.TextInput, validators=[len_check])
    email = forms.CharField(widget=forms.EmailInput, validators=[validators.EmailValidator(message="Enter a valid mail")])
    age = forms.IntegerField(validators=[validators.MaxValueValidator(33, message='Age must be maximum 33'), validators.MinValueValidator(15, message='Age must be minimum 15')])
    file = forms.FileField(validators=[validators.FileExtensionValidator(allowed_extensions=['pdf','png'], message='File extension must be .pdf')])

class PasswordValidationProject(forms.Form):
    name = forms.CharField(widget=forms.TextInput)
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)
    
    def clean(self):
        cleaned_data = super().clean()
        val_pass = self.cleaned_data['password']
        val_con_pass = self.cleaned_data['confirm_password']
        val_name = self.cleaned_data['name']
        if val_pass != val_con_pass:
            raise forms.ValidationError("Password doesn't match")
        if len(val_name) < 15:
            raise forms.ValidationError("Name must be at least 15 characters")