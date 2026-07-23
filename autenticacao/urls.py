from django.urls import path
from autenticacao.views import login, cadastrar, secreto



urlpatterns = [
    path('', login, name='login'),
    path('cadastrar/', cadastrar, name='cadastrar'),
    path('secreto/', secreto, name='secreto')
]