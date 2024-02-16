from django import forms

class ReportForm(forms.Form):
    username = forms.CharField(label="Username", max_length=100, widget=forms.TextInput(attrs={'class':'form-control'}))
    problem = forms.CharField(label="Problem", max_length=1000, widget=forms.TextInput(attrs={'class':'form-control'}))
