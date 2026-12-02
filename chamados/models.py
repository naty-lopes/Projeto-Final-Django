from django.db import models
from django.contrib.auth.models import User
class Chamado(models.Model):
    STATUS=[('Aberto','Aberto'),('Em andamento','Em andamento'),('Resolvido','Resolvido')]
    PRIORIDADES=[('Baixa','Baixa'),('Média','Média'),('Alta','Alta')]
    solicitante=models.ForeignKey(User,on_delete=models.CASCADE,related_name='chamados')
    titulo=models.CharField(max_length=120)
    descricao=models.TextField()
    CATEGORIAS = [
        ('Geral', 'Geral'),
        ('Acesso', 'Acesso'),
        ('Incidente', 'Incidente'),
        ('Sistema', 'Sistema'),
    ]

    categoria = models.CharField(
        max_length=60,
        choices=CATEGORIAS,
        default='Geral'
    )
    prioridade=models.CharField(max_length=10,choices=PRIORIDADES,default='Média')
    status=models.CharField(max_length=20,choices=STATUS,default='Aberto')
    criado_em=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'#{self.pk} - {self.titulo}'
class Comentario(models.Model):
    chamado=models.ForeignKey(Chamado,on_delete=models.CASCADE,related_name='comentarios')
    autor=models.ForeignKey(User,on_delete=models.CASCADE)
    texto=models.TextField()
    criado_em=models.DateTimeField(auto_now_add=True)
