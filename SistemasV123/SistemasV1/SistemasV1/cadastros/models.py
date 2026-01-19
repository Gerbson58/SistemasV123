from django.db import models

class Produto(models.Model):
    nome=models.CharField(max_length=50)
    descricao=models.CharField(max_length=50, verbose_name='Descrição')
    def __str__(self):
        return"({}({})".format(self.nome,self.descricao)
    
class Atividade(models.Model):
     id_atividade=models.IntegerField(max_length=50)
     descricao=models.CharField(max_length=50, verbose_name='Descrição')
     pontos=models.CharField(max_length=50)
     detalhes=models.CharField(max_length=50)
     
     Produto=models.ForeignKey(Produto, on_delete=models.PROTECT)
    
     def __str__(self):
        return"({}({})".format(self.id,self.descricao,self.pontos,self.detalhes)
