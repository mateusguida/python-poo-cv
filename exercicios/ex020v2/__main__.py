import peewee

# Versão melhorada e mais segura do exercicio 20

db = peewee.SqliteDatabase('exercicios/ex020v2/cad.db')

class Pessoa(peewee.Model):
    nome = peewee.CharField(max_length=40, unique=True, null=False)
    bairro = peewee.CharField(max_length=10)

    class Meta:
        database = db
        table_name = 'tab_pessoa_v2'

try:
    with db.connection_context():
        db.connect()
        db.create_tables([Pessoa])
except Exception as e:
    print(f"Algo deu errado: {e}")

# Inclusão de pessoas
#try:
#    with db.connection_context():
#        nova, status = Pessoa.get_or_create(nome='Mateus', bairro='Centro')
#        if status:
#            print(f'Pessoa {nova.nome} cadastrada com sucesso!')
#        else:
#            print(f'Não consegui cadastrar a pessoa {nova.nome}.')
#except Exception as e:
#    print(f"Algo deu errado: {e}")
#
## Alteração de dados
#try:
#    with db.connection_context():
#        pess = Pessoa.get_by_id(3)
#        pess.bairro = 'Copacabana'
#        pess.save()
#        print(f'Pessoa {pess.nome} atualizada com sucesso!')
#except Pessoa.DoesNotExist:
#    print('Pessoa não encontrada.')
#
## Exclusão de dados
#
#try:
#    with db.connection_context():
#        pess = Pessoa.get_by_id(2)
#        pess.delete_instance()
#        print(f'Pessoa {pess.nome} excluída com sucesso!')
#except Pessoa.DoesNotExist:
#    print('Pessoa não encontrada.')
#
## Listagem de Pessoas
#try:
#    with db.connection_context():
#        galera = Pessoa.select().order_by(Pessoa.nome)
#        if galera:
#            for pessoa in galera:
#                print(f'Nome: {pessoa.nome} - Bairro: {pessoa.bairro}')
#        else:
#            print('Não há pessoas cadastradas.')
#except Exception as e:
#    print(f"Algo deu errado: {e}")
#