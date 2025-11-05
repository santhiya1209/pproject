from django import forms
# from django.contrib.auth.forms import UserCreationForm
# from django.contrib.auth.models import User


from django import forms
from .models import ShippingAddress

class ShippingAddressForm(forms.ModelForm):
    class Meta:
        model = ShippingAddress
        fields = ['address_line1', 'address_line2', 'city', 'state', 'zip_code', 'country']

class PaymentForm(forms.Form):
    # Add fields for payment method (e.g., credit card number, expiry, CVC)
    # For real-world applications, integrate with a payment gateway like Stripe or PayPal.
    card_number = forms.CharField(label='Card Number', max_length=16)
    expiry_month = forms.CharField(label='Expiry Month', max_length=2)
    expiry_year = forms.CharField(label='Expiry Year', max_length=4)
    cvc = forms.CharField(label='CVC', max_length=4)
