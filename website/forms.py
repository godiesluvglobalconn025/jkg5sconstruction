from django import forms
from .models import ContactInquiry, Service


class ContactInquiryForm(forms.ModelForm):
    """Minimalistic Contact Us & Free Site Visit form with an itemized service dropdown."""

    service = forms.ModelChoiceField(
        queryset=Service.objects.none(),
        empty_label='Select a service...',
        required=True,
        widget=forms.Select(attrs={'class': 'form-select'}),
        error_messages={
            'required': 'Please select a service.',
        },
        label='Service Needed',
    )

    class Meta:
        model = ContactInquiry
        fields = [
            'full_name',
            'phone',
            'email',
            'project_location',
            'preferred_contact',
            'message',
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Your full name',
                'autocomplete': 'name',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Phone or WhatsApp number',
                'autocomplete': 'tel',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'Email address (optional)',
                'autocomplete': 'email',
            }),
            'project_location': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'City / State (e.g. Bauchi, Jos)',
            }),
            'preferred_contact': forms.Select(attrs={
                'class': 'form-select',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Briefly describe your project or inquiry...',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['service'].queryset = Service.objects.filter(is_active=True)

    def clean_phone(self):
        phone = (self.cleaned_data.get('phone') or '').strip()
        digits = ''.join(ch for ch in phone if ch.isdigit())
        if len(digits) < 7:
            raise forms.ValidationError('Please enter a valid phone number.')
        return phone

    def save(self, commit=True):
        inquiry = super().save(commit=False)
        selected_service = self.cleaned_data.get('service')
        if commit:
            inquiry.save()
            if selected_service:
                inquiry.services.set([selected_service])
        return inquiry
