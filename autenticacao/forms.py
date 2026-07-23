from django import forms



class LoginForms(forms.Form):
    nome = forms.CharField(
        label='Nome de usuário',
        required=True,
        widget= forms.TextInput(
            attrs={
                'id': 'nome',
            }
        )
    )
    senha = forms.CharField(
        label='Senha',
        required=True,
        max_length=50,
        widget= forms.PasswordInput(
            attrs={
                'id': 'senha',
            }
        )
    )

    def clean_nome(self):
        nome = self.cleaned_data.get('nome')
        nome = nome.strip()

        if ' ' in nome:
            raise forms.ValidationError('Não use espaços neste campo')

        return nome





class CadastroForms(forms.Form):
    nome = forms.CharField(
        required=True,
        max_length=100,
        label='Nome',
        widget= forms.TextInput(
            attrs={
                'id': 'nome',
            }
        )
    )
    email = forms.EmailField(
        required=True,
        max_length=100,
        label='Email',
        widget= forms.EmailInput(
            attrs={
                'id': 'email',
            }
        )
    )
    senha = forms.CharField(
        required=True,
        max_length=50,
        label='Senha',
        widget= forms.PasswordInput(
            attrs={
                'id': 'senha',
            }
        )
    )

    def clean_nome(self):
        nome = self.cleaned_data.get('nome')
        nome = nome.strip()

        if ' ' in nome:
            raise forms.ValidationError('Não use espaços neste campo')

        return nome
