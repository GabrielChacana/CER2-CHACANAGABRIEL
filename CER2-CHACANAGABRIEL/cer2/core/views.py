from django.shortcuts import render, redirect, get_object_or_404


from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .forms import CustomRegistrationForm

from .models import Evento
from django.contrib.auth.decorators import login_required


# Create your views here.

def home(request):
    return render(request, 'core/home.html')


def comentario(request):
    return render(request, 'core/comentario.html')


def registro(request):
    if request.method == 'POST':
        form = CustomRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()  
            login(request, user)  
            return redirect('home')  

    else:
        form = CustomRegistrationForm()
        
    return render(request, 'core/registro.html', {'form': form})




def eventos(request):
    lista_de_eventos = Evento.objects.all()
    
    
    eventos_inscritos_ids = [] 
    
    
    if request.user.is_authenticated:
        eventos_inscritos_ids = request.user.eventos_asistidos.values_list('id', flat=True)
    
    contexto = {
        'eventos': lista_de_eventos,
        'eventos_inscritos_ids': eventos_inscritos_ids 
    }
    return render(request, 'core/eventos.html', contexto)



@login_required
def registrar_evento(request, evento_id):
    if request.method == 'POST':
        evento = get_object_or_404(Evento, id=evento_id)
        
        if evento.plazas_disponibles > 0 and request.user not in evento.asistentes.all():
            evento.asistentes.add(request.user)
            evento.plazas_disponibles -= 1
            evento.save()
            
    return redirect('eventos')


@login_required
def anular_evento(request, evento_id):
    if request.method == 'POST':
        evento = get_object_or_404(Evento, id=evento_id)
        
        if request.user in evento.asistentes.all():
            evento.asistentes.remove(request.user)
            evento.plazas_disponibles += 1
            evento.save()
            
    return redirect('eventos')