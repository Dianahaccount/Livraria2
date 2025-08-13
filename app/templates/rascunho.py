def editar(request, id):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        telefone = request.POST.get('telefone')
        matricula = request.POST.get('matricula')
        ant = Aluno.objects.get(id=id)
        ant.nome = nome
        ant.telefone = telefone
        ant.matricula = matricula
        ant.save()
        return redirect('index')
    dados = Aluno.objects.get(id=id)
    return render(request, 'editar.html', {'dados': dados})

{% extends 'base.html' %}
{% load static %}
{% block content %}

<section">
    <form action="{% url 'editar' dados.id %}" method="POST">
        {% csrf_token %}
        <div>
            <label>Nome:</label>
            <input type="text" id="nome" name="nome" value="{{ dados.nome }}">
        </div>
        <div>
            <label>Telefone:</label>
            <input type="text" id="telefone" name="telefone" value="{{ dados.telefone }}">
        </div>
        <div>
            <label>Matrícula:</label>
            <input type="text" id="matricula" name="matricula" value="{{ dados.matricula }}">
        </div>
        <button type="submit">Salvar</button>
    </form>

</section>

{% endblock %}