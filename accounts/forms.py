
from django import forms


class FirstTimePasswordForm(forms.Form):
    new_password = forms.CharField(
        min_length=8,
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Create a password (minimum 8 characters)',
                'autocomplete': 'new-password',
            }
        )
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Confirm your password',
                'autocomplete': 'new-password',
            }
        )
    )

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('new_password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")

        return cleaned_data
