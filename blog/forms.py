from django import forms

class ContactForm(forms.Form):
    nome = forms.CharField(max_length=100, label='Nome')
    email = forms.EmailField(label='E-mail')
    mensagem = forms.CharField(widget=forms.Textarea, label='Mensagem')
