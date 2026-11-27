from django import forms
from .models import Profile


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ['name', 'bio', 'profile_picture']

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Your name',
            }),

            'bio': forms.TextInput(attrs={
                'placeholder': 'Write something about yourself',
            }),
        }
