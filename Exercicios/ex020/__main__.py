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
        
db.connect()
db.create_tables([Pessoa])

galera = Pessoa.select()

if galera.exists():
    for pessoa in galera:
        print(f"{pessoa.nome} mora em {pessoa.bairro}")
else:
    print("Pessoa não encontrada.")

db.close()