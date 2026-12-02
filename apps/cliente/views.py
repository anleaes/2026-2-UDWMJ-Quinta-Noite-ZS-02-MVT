from django.shortcuts import render, get_object_or_404, redirect
from .forms import ClienteForm
from .models import Cliente
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url='/contas/login/')
def add_cliente(request):
    template_name = 'cliente/add_cliente.html'
    context = {}
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            f = form.save(commit=False)
            f.save()
            form.save_m2m()
            return redirect('cliente:list_cliente')
    form = ClienteForm()
    context['form'] = form
    return render(request, template_name, context)

def list_cliente(request):
    template_name = 'cliente/list_cliente.html'
    cliente = Cliente.objects.filter()
    context = {
        'cliente': cliente,
    }
    return render(request, template_name, context)

@login_required(login_url='/contas/login/')
def edit_cliente(request, id_cliente):
    template_name = 'cliente/add_cliente.html'
    context ={}
    cliente = get_object_or_404(Cliente, id=id_cliente)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect('cliente:list_cliente')
    form = ClienteForm(instance=cliente)
    context['form'] = form
    return render(request, template_name, context)

@login_required(login_url='/contas/login/')
def delete_cliente(request, id_cliente):
    cliente = Cliente.objects.get(id=id_cliente)
    cliente.delete()
    return redirect('cliente:list_cliente')