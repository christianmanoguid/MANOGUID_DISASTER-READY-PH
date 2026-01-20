from django import forms
from .models import DisasterType, Guide, EmergencyHotline, Checklist, CommunityPost

# ---------------- Contact Form ----------------
class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your name'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your email'})
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Your message'})
    )

# ---------------- DisasterType Form ----------------
class DisasterTypeForm(forms.ModelForm):
    class Meta:
        model = DisasterType
        fields = ['name', 'description', 'image']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Disaster name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Description'}),
        }

# ---------------- Guide Form ----------------
class GuideForm(forms.ModelForm):
    class Meta:
        model = Guide
        fields = ['title', 'content', 'disaster', 'image']  # <-- added image
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Guide title'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Guide content'}),
        }

# ---------------- EmergencyHotline Form ----------------
class EmergencyHotlineForm(forms.ModelForm):
    class Meta:
        model = EmergencyHotline
        fields = ['name', 'phone_number', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Hotline name'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone number'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Description'}),
        }

# ---------------- Checklist Form ----------------
class ChecklistForm(forms.ModelForm):
    class Meta:
        model = Checklist
        fields = ['item']
        widgets = {
            'item': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Add new checklist item'}),
        }

# ---------------- CommunityPost Form ----------------
class CommunityPostForm(forms.ModelForm):
    class Meta:
        model = CommunityPost
        fields = ['content', 'guide']  # Add 'guide' to the form fields
        widgets = {
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Write your post...'}),
            'guide': forms.Select(attrs={'class': 'form-control'})  # Add a dropdown for guides
        }
