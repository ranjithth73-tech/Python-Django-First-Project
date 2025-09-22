from django import forms
from . models import Booking,ContactMessage



class DateInput(forms.DateInput):
    input_type = 'date'


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = '__all__'

        widgets = {
            'book_date' : DateInput
        }

        labels = {
            'pat_name': 'Patient Name',
            'pat_phone' : 'Patient Phone',
            'pat_email' : 'Patient Email',
            'doc_name' : 'Doctor Name',
            'book_date' : 'Booking Date',
    
        }


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name' : forms.TextInput(attrs={'class' : 'form-control'}),
            'email' : forms.EmailInput(attrs={'class' : 'form-control'}),
            'subject' : forms.TextInput(attrs={'class' : 'form-control'}),
            'message' : forms.Textarea(attrs={'class' : 'form-control'}),
        }