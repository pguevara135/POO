from pathlib import Path
import peewee

nome_banco = 'cad.db'
caminho_banco = Path(__file__).parent / nome_banco
db = peewee.SqliteDatabase(str(caminho_banco))

class Pessoa(peewee.Model):
    nome = peewee.CharField(max_length=40, unique=True, null=False)
    bairro = peewee.CharField(max_length=10)
    
    class Meta:
        database = db
        table_name = "tab_pessoa"
        
try:
    with db.connection_context():
        db.create_tables([Pessoa])
except Exception as e:
    print(f"Erro ao criar tabelas: {e}")

#Inclusao de Pessoa
try:
    with db.connection_context():
        nova, status = Pessoa.get_or_create(nome="Julia", bairro="Cambui")
        if status:
            print(f"Pessoa {nova.nome} cadastrada com sucesso!")
        else:
            print(f"Nao foi possivel cadastrar {nova.nome}.")
except Exception as e:
    print(f"Erro ao cadastrar pessoa: {e}")
    
    
# Alteracao de dados de uma pessoa
try:
    with db.connection_context():
        pessoa = Pessoa.get_by_id(4)
        pessoa.nome = "Carla"
        pessoa.save()
        print(f"Pessoa {pessoa.nome} alterada com sucesso!")
except Pessoa.DoesNotExist:
    print("Pessoa não encontrada, nao foi possivel alterar.")
    
# Exclusao de uma pessoa
try:
    with db.connection_context():
        pessoa = Pessoa.get_by_id(4)
        pessoa.delete_instance()
        print(f"Pessoa {pessoa.nome} excluida com sucesso!")
except Pessoa.DoesNotExist:
    print("Pessoa não encontrada, nao foi possivel excluir.")

# Listagem de pessoas cadastradas
try:
    with db.connection_context():
        galera = Pessoa.select().order_by(Pessoa.nome) # Select * from tab_pessoa order by nome

        if galera.exists():
            for pessoa in galera:
                print(f"{pessoa.nome} mora em {pessoa.bairro}")
        else:
            print("Pessoa não encontrada.")
except Exception as e:
    print(f"Erro ao listar pessoas: {e}")