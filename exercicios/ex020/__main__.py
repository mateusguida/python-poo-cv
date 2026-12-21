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

# Inclusão de pessoas

nova, status = Pessoa.get_or_create(nome='Mateus', bairro='Centro')
if status:
    print(f'Pessoa {nova.nome} cadastrada com sucesso!')
else:
    print(f'Não consegui cadastrar a pessoa {nova.nome}.')

# Alteração de dados
try:
    pess = Pessoa.get_by_id(3)
    pess.bairro = 'Copacabana'
    pess.save()
    print(f'Pessoa {pess.nome} atualizada com sucesso!')
except Pessoa.DoesNotExist:
    print('Pessoa não encontrada.')

# Exclusão de dados

try:
    pess = Pessoa.get_by_id(2)
    pess.delete_instance()
    print(f'Pessoa {pess.nome} excluída com sucesso!')
except Pessoa.DoesNotExist:
    print('Pessoa não encontrada.')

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