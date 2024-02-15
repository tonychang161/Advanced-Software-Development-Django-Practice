from django import forms

class ReportForm(forms.Form):
    username = forms.CharField(label="Username", max_length=100)
    problem = forms.CharField(label="Problem", max_length=1000)
