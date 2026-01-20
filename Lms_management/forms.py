from django import forms

from Lms_management.models import Borrower, Booking, Contact


class borrowerform(forms.ModelForm):
    class Meta:
        model = Borrower
        fields = '__all__'


class bookingform(forms.ModelForm):
    class Meta:
        model = Booking
        fields = '__all__'

class contactform(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'