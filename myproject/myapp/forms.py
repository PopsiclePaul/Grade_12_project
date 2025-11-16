from django import forms
from .models import Contact


class LoginForm(forms.Form):
    email = forms.EmailField(label='Email')
    password = forms.CharField(label='Password', max_length=100, widget=forms.PasswordInput)


from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100)
    #class_field = forms.CharField(label='Class', max_length=20)  # Added Class field
    course = forms.CharField(label='Course', max_length=100)
    contactno = forms.CharField(label='Contact No', max_length=10)
    email = forms.EmailField(label='Email')
    address = forms.CharField(label='Address', max_length=100)
    pwd = forms.CharField(label='Password', max_length=100, widget=forms.PasswordInput)  # Added widget for password

    def save(self, commit=True):
        # Create a Contact instance
        contact = Contact(
            name=self.cleaned_data['name'],
            #class_field=self.cleaned_data['class_field'],  # Add class_field here
            course=self.cleaned_data['course'],
            contactno=self.cleaned_data['contactno'],
            email=self.cleaned_data['email'],
            address=self.cleaned_data['address'],
            pwd=self.cleaned_data['pwd']
        )

        # Save the instance if commit=True
        if commit:
            contact.save()
        
        return contact

    

