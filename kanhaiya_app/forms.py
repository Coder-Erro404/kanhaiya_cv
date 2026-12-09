from django import forms


class ContactForm(forms.Form):
    first_name = forms.CharField(
        max_length=255,
        strip=True,
        widget=forms.TextInput(attrs={"autocomplete": "given-name", "placeholder": "Your first name"}),
    )
    last_name = forms.CharField(
        max_length=255,
        required=False,
        strip=True,
        widget=forms.TextInput(attrs={"autocomplete": "family-name", "placeholder": "Your last name"}),
    )
    email = forms.EmailField(
        max_length=100,
        widget=forms.EmailInput(attrs={"autocomplete": "email", "placeholder": "you@example.com"}),
    )
    message = forms.CharField(
        max_length=10000,
        strip=True,
        widget=forms.Textarea(attrs={"rows": 4, "placeholder": "How can I help?"}),
    )
