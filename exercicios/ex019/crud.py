import sqlite3

NOME_BANCO = "exercicios/ex019/cadastro.db"

def criar_banco() -> bool:
    try:
      with sqlite3.connect(NOME_BANCO) as db:
        cursor = db.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS pessoas (cod INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, altura REAL NOT NULL);")
        return True

    except sqlite3.Error as e:
        print(f"[ERRO] Ocorreu um erro ao criar o banco de dados: {e}") 

def cadastro_em_massa():
    cad_pessoas = [
        ("1", "Alice", "1.65"),
        ("2", "Bob", "1.80"),
        ("3", "Charlie", "1.75"),
        ("4", "Diana", "1.60"),
        ("5", "Ethan", "1.85")
    ]

    try:
      with sqlite3.connect(NOME_BANCO) as db:
         cursor = db.cursor()
         cursor.executemany("INSERT INTO pessoas (cod, nome, altura) VALUES (?, ?, ?);", cad_pessoas)
         db.commit()
         print("\nCadastro em massa realizado com sucesso!")
    except sqlite3.Error as e:
        print(f"[ERRO] Ocorreu um erro ao realizar o cadastro em massa: {e}")

def cadastrar_pessoa() -> bool:
    print("\n ==== NOVO CADASTRO DE PESSOA ====")

    # Leitura e validação dos dados
    val_nome = input("Nome: ").strip()
    if not val_nome:
        print("\n[ERRO] O nome não pode ser vazio!")
        return False

    val_altura = input("Altura (em metros): ").strip().replace(",", ".")
    if not val_altura:
        print("\n[ERRO] A altura não pode ser vazia!")
        return False
    try:
        val_altura = float(val_altura)
        if val_altura <= 0.30 or val_altura >= 3.00:
            print("\n[ERRO] Valor incoerente para altura!")
            return False
    except ValueError:
        print("\n[ERRO] A altura deve ser um número válido!")
        return False

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cursor = db.cursor()
            cursor.execute("INSERT INTO pessoas (nome, altura) VALUES (?, ?);", (val_nome, val_altura))
            db.commit()
            print(f"\nCadastro de {val_nome} realizado com sucesso!")
            return True
    except sqlite3.Error as e:
        print(f"[ERRO] Ocorreu um erro ao cadastrar a pessoa: {e}")
        return False

def listar_pessoas() -> bool:
    print("\n --- LISTAGEM COMPLETA DE PESSOAS CADASTRADAS ---")
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cursor = db.cursor()
            cursor.execute("SELECT cod, nome, altura FROM pessoas ORDER BY nome;")
            primeiro = cursor.fetchone()

            if not primeiro:
                print("\n[INFO] Nenhuma pessoa cadastrada.")
                return True

            print("\n" + "=" * 45)
            print(f"{'CÓD':<6}{'NOME':<28}{'ALTURA (m)':>8}")
            print(f"-" * 45)

            vcod, vnome, valtura = primeiro
            print(f"{vcod:<6}{vnome:<28}{valtura:>8.2f} m")
            for vcod, vnome, valtura in cursor:
                print(f"{vcod:<6}{vnome:<28}{valtura:>8.2f} m")
            print("\n" + "=" * 45)
            return True
        
    except sqlite3.Error as erro:
        print(f"[ERRO] Ocorreu um erro ao listar as pessoas: {erro}")
        return False

def atualizar_pessoa() -> bool:
    print("\n --- ATUALIZAÇÃO DE DADOS CADASTRAIS ---")
        
    # Listar todos
    listar_pessoas()
        
    # Perguntar o ID da alteração
    entrada = input("Digite o código da pessoa que deseja alterar os dados: ").strip()
    if not entrada.isdigit():
        print("\n[ERRO] O código deve ser um número inteiro!")
        return False
        
    # Buscar se a pessoa existe
    vcod = int(entrada)
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cursor = db.cursor()
            cursor.execute("SELECT nome, altura FROM pessoas WHERE cod = ?;", (vcod,))
            pessoa = cursor.fetchone()
                
            if not pessoa:
                print(f"\n[ERRO] Nenhuma pessoa encontrada com o código {vcod}.")
                return False
    
            # Mostrar os dados da pessoa
            vnome, valtura = pessoa
            print("[ALERTA] Pressione [ENTER] para manter o valor atual.")
    
            # Atualizar os dados da pessoa
            novo_nome = input(f"Digite o novo nome para {vnome}: ").strip()
            if not novo_nome:
                novo_nome = vnome  # Mantém o nome atual se não for fornecido um novo
            nova_altura = input(f"Digite a nova altura para {vnome} (em metros): ").strip().replace(",", ".")
            if not nova_altura:
                nova_altura = valtura  # Mantém a altura atual se não for fornecida uma nova
            else:
                try:
                    nova_altura = float(nova_altura)
                    if nova_altura <= 0.30 or nova_altura >= 3.00:
                        print("\n[ERRO] Valor incoerente para altura!")
                        return False
                except ValueError:
                    print("\n[ERRO] A altura deve ser um número real!")
                return False

            cursor.execute("UPDATE pessoas SET nome = ?, altura = ? WHERE cod = ?;", (novo_nome, float(nova_altura), vcod))
            print(f"\n[INFO] Dados da pessoa {vnome} atualizados com sucesso!")
            return True
    
    except sqlite3.Error as erro:
        print(f"[ERRO] Ocorreu um erro ao buscar a pessoa: {erro}")
        return False

def excluir_pessoa() -> bool:
    print("\n --- EXCLUSÃO DE PESSOAS ---")
    
    # Listar todos
    listar_pessoas()
    
    # Perguntar o ID da exclusão
    entrada = input("Digite o código da pessoa que deseja excluir: ").strip()
    if not entrada.isdigit():
        print("\n[ERRO] O código deve ser um número inteiro!")
        return False
    
    # Buscar se a pessoa existe
    vcod = int(entrada)
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cursor = db.cursor()
            cursor.execute("SELECT nome, altura FROM pessoas WHERE cod = ?;", (vcod,))
            pessoa = cursor.fetchone()
            
            if not pessoa:
                print(f"\n[ERRO] Nenhuma pessoa encontrada com o código {vcod}.")
                return False

            # Mostrar os dados da pessoa
            vnome, valtura = pessoa
            print(f"\nPessoa encontrada: {vnome}, Altura: {valtura:.2f} m")

            # Perguntar se deseja realmente excluir
            conf = input("Deseja realmente excluir esta pessoa? (s/n): ").strip().lower()
            if conf != 's':
                print("\n[INFO] Exclusão cancelada.")
                return True

            # Excluir a pessoa do banco de dados
            cursor.execute("DELETE FROM pessoas WHERE cod = ?;", (vcod,))
            print(f"\n[INFO] Pessoa {vnome} excluída com sucesso!")
            return True

    except sqlite3.Error as erro:
        print(f"[ERRO] Ocorreu um erro ao buscar a pessoa: {erro}")
        return False

def buscar_por_nome() -> bool:
    print("\n --- BUSCA DE PESSOA POR NOME ---")
    nome = input("Digite o nome da pessoa: ").strip()
    if not nome:
        print("\n[ERRO] O nome não pode ser vazio!")
        return False

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cursor = db.cursor()
            cursor.execute("SELECT cod, nome, altura FROM pessoas WHERE nome LIKE ? ORDER BY nome;", (f"%{nome}%",))
            primeiro = cursor.fetchone()
            
            if not primeiro:
                print(f"\n[INFO] Nenhuma pessoa cadastrada com o termo {nome}.")
                return True
            
            print("\n" + "=" * 45)
            print(f"{'CÓD':<6}{'NOME':<28}{'ALTURA (m)':>8}")
            print(f"-" * 45)
            
            vcod, vnome, valtura = primeiro
            print(f"{vcod:<6}{vnome:<28}{valtura:>8.2f} m")
            for vcod, vnome, valtura in cursor:
                print(f"{vcod:<6}{vnome:<28}{valtura:>8.2f} m")
                print("\n" + "=" * 45)
            return True

    except sqlite3.Error as erro:
        print(f"[ERRO] Ocorreu um erro ao buscar a pessoa: {erro}")
        return False