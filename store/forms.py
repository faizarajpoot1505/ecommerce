from django import forms

class CheckoutForm(forms.Form):
    name = forms.CharField(max_length=200)
    phone = forms.CharField(max_length=20)
    address = forms.CharField(widget=forms.Textarea)
    