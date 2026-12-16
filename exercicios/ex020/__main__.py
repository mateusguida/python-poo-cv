import peewee

db = peewee.SqliteDatabase('exercicios/ex020/cad.db')

class Pessoa(peewee.Model):
    nome = peewee.CharField(max_length=40, unique=True, null=False)
    bairro = peewee.CharField(max_length=10)

    class Meta:
        database = db
        table_name = 'tab_pessoa'

db.connect()
db.create_tables([Pessoa])

# Listagem de Pessoas

galera = Pessoa.select().order_by(Pessoa.nome)

# Comando ilustrativo para ver o comando SQL gerado pelo Peewee
# print(galera.sql())

if galera:
    for pessoa in galera:
        print(f'Nome: {pessoa.nome} - Bairro: {pessoa.bairro}')
else:
    print('Não há pessoas cadastradas.')

db.close()