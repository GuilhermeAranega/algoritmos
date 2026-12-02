# ============================================================
# BiblioPy - Sistema de gerenciamento de biblioteca
# Aluno: Guilherme Aranega
# RA: 02610624
# Disciplina: Algoritmos e Programacao - UNIVAP
# Desafio 2 - Etapa 1 e Etapa 2
# ============================================================

# Variaveis compostas globais: os dados ficam em memoria
# durante toda a execucao do programa.
livros = []
usuarios = []
emprestimos = []
historico_emprestimos = []
devolucoes = []

TIPOS_VALIDOS = ["estudante", "professor", "funcionario"]


# Confere se o texto e um numero inteiro, olhando caractere por caractere.
# Parametro: texto digitado. Retorno: True se for inteiro, False se nao for.
def texto_e_inteiro(texto):
    if texto == "":
        return False

    posicao = 0
    if texto[0] == "-":
        if len(texto) == 1:
            return False
        posicao = 1

    while posicao < len(texto):
        digito = texto[posicao]
        if digito not in "0123456789":
            return False
        posicao = posicao + 1

    return True


# Le um texto digitado pelo usuario.
# Parametro: mensagem mostrada na tela. Retorno: o texto digitado.
def ler_texto(mensagem):
    valor = input(mensagem)
    return valor


# Le um numero inteiro digitado pelo usuario.
# Parametro: mensagem mostrada na tela.
# Retorno: o numero, ou None se o valor nao for um inteiro.
def ler_inteiro(mensagem):
    valor = input(mensagem)
    if texto_e_inteiro(valor) == False:
        return None
    return int(valor)


# Ajusta o tipo do usuario. Aceita a palavra funcionario com acento.
# Parametro: tipo digitado. Retorno: o tipo no formato usado pelo sistema.
def normalizar_tipo(tipo):
    if tipo == "funcionário":
        tipo = "funcionario"
    return tipo


# Mostra o menu principal e le a opcao escolhida.
# Retorno: a opcao digitada pelo usuario.
def exibir_menu():
    print()
    print("BIBLIOPY")
    print("1 - Cadastrar livro")
    print("2 - Cadastrar usuário")
    print("3 - Listar livros")
    print("4 - Listar usuários")
    print("5 - Realizar empréstimo")
    print("6 - Realizar devolução")
    print("7 - Consultar situação de um livro")
    print("8 - Consultar resumo da biblioteca")
    print("9 - Alterar cadastro de livro")
    print("10 - Alterar cadastro de usuário")
    print("11 - Excluir livro")
    print("12 - Excluir usuário")
    print("13 - Visualizar matriz de movimentação")
    print("14 - Consultar análise estatística")
    print("15 - Consultar ranking de livros")
    print("16 - Realizar busca recursiva")
    print("17 - Consultar soma recursiva de empréstimos")
    print("18 - Gerar relatório consolidado")
    print("0 - Encerrar aplicação")
    opcao = input("Informe a opção desejada: ")
    return opcao


# Busca um livro pelo codigo de forma recursiva.
# Parametros: lista de livros, codigo procurado e indice atual da busca.
# Retorno: o livro encontrado ou None, se chegar ao fim da lista.
def buscar_livro_recursivo(lista_livros, codigo, indice):
    # Caso-base: o indice passou do final da lista
    if indice >= len(lista_livros):
        return None

    # Caso-base: o livro da posicao atual e o procurado
    livro_atual = lista_livros[indice]
    if livro_atual["codigo"] == codigo:
        return livro_atual

    # Chamada recursiva: avanca para o proximo indice
    return buscar_livro_recursivo(lista_livros, codigo, indice + 1)


# Localiza um livro pelo codigo, comecando a busca no indice 0.
# Parametros: lista de livros e codigo. Retorno: o livro ou None.
def buscar_livro(lista_livros, codigo):
    return buscar_livro_recursivo(lista_livros, codigo, 0)


# Localiza um usuario pelo codigo, percorrendo a lista com for.
# Parametros: lista de usuarios e codigo. Retorno: o usuario ou None.
def buscar_usuario(lista_usuarios, codigo):
    for usuario in lista_usuarios:
        if usuario["codigo"] == codigo:
            return usuario
    return None


# Soma de forma recursiva a quantidade de exemplares disponiveis.
# Parametros: lista de livros e indice atual. Retorno: a soma.
def somar_disponiveis(lista_livros, indice):
    if indice >= len(lista_livros):
        return 0
    quantidade = lista_livros[indice]["quantidade_disponivel"]
    return quantidade + somar_disponiveis(lista_livros, indice + 1)


# Soma de forma recursiva os exemplares que estao emprestados no momento.
# Parametros: lista de livros e indice atual. Retorno: a soma.
def somar_emprestados(lista_livros, indice):
    if indice >= len(lista_livros):
        return 0
    livro_atual = lista_livros[indice]
    emprestados = livro_atual["quantidade_total"] - livro_atual["quantidade_disponivel"]
    return emprestados + somar_emprestados(lista_livros, indice + 1)


# Soma de forma recursiva os valores de uma lista de emprestimos.
# Parametros: lista numerica e indice atual. Retorno: a soma acumulada.
def somar_emprestimos_recursivo(lista_valores, indice):
    # Caso-base: nao ha mais elementos para somar
    if indice >= len(lista_valores):
        return 0

    # Chamada recursiva e retorno acumulado
    valor_atual = lista_valores[indice]
    return valor_atual + somar_emprestimos_recursivo(lista_valores, indice + 1)


# Conta quantos emprestimos ja foram feitos de um livro, usando o historico.
# Parametro: codigo do livro. Retorno: a quantidade encontrada.
def contar_emprestimos_livro(codigo_livro):
    total = 0
    for registro in historico_emprestimos:
        if registro["codigo_livro"] == codigo_livro:
            total = total + 1
    return total


# Conta quantos emprestimos um usuario ja realizou, usando o historico.
# Parametro: codigo do usuario. Retorno: a quantidade encontrada.
def contar_emprestimos_usuario(codigo_usuario):
    total = 0
    for registro in historico_emprestimos:
        if registro["codigo_usuario"] == codigo_usuario:
            total = total + 1
    return total


# Verifica se o livro possui algum emprestimo ativo.
# Parametro: codigo do livro. Retorno: True se houver, False se nao houver.
def livro_tem_emprestimo_ativo(codigo_livro):
    for emprestimo in emprestimos:
        if emprestimo["codigo_livro"] == codigo_livro:
            return True
    return False


# Verifica se o usuario possui algum emprestimo ativo.
# Parametro: codigo do usuario. Retorno: True se houver, False se nao houver.
def usuario_tem_emprestimo_ativo(codigo_usuario):
    for emprestimo in emprestimos:
        if emprestimo["codigo_usuario"] == codigo_usuario:
            return True
    return False


# Monta uma lista numerica com a quantidade de emprestimos de cada livro.
# Retorno: lista de numeros, na mesma ordem da lista de livros.
def montar_lista_quantidades_por_livro():
    lista_valores = []
    for livro in livros:
        quantidade = contar_emprestimos_livro(livro["codigo"])
        lista_valores.append(quantidade)
    return lista_valores


# Soma a quantidade total de exemplares de todos os livros.
# Retorno: o total de exemplares.
def somar_total_exemplares():
    total = 0
    for livro in livros:
        total = total + livro["quantidade_total"]
    return total


# Monta uma nova lista sem o item informado.
# Parametros: lista original e item que deve sair. Retorno: a nova lista.
def lista_sem_item(lista, item_alvo):
    nova_lista = []
    for item in lista:
        if item is not item_alvo:
            nova_lista.append(item)
    return nova_lista


# Pede confirmacao para exclusao. Aceita s, S, sim, Sim ou SIM.
# Parametro: mensagem do pedido. Retorno: True se confirmou, False se cancelou.
def confirmar_exclusao(mensagem):
    resposta = ler_texto(mensagem)
    if resposta == "s" or resposta == "S" or resposta == "sim" or resposta == "Sim" or resposta == "SIM":
        return True
    return False


# Realiza o cadastro de um novo livro, validando as regras de negocio.
# Nao recebe parametros e nao tem retorno. Os dados vao para a lista global.
def cadastrar_livro():
    print()
    print("--- Cadastro de livro ---")

    codigo = ler_texto("Codigo do livro: ")
    if codigo == "":
        print("O codigo do livro e obrigatorio.")
        return

    if buscar_livro(livros, codigo) is not None:
        print("Ja existe um livro cadastrado com esse codigo.")
        return

    titulo = ler_texto("Titulo da obra: ")
    if titulo == "":
        print("O titulo nao pode ficar vazio.")
        return

    autor = ler_texto("Nome do autor: ")
    if autor == "":
        print("O nome do autor e obrigatorio.")
        return

    categoria = ler_texto("Categoria da obra: ")
    if categoria == "":
        print("A categoria deve ser informada.")
        return

    quantidade_total = ler_inteiro("Quantidade total de exemplares: ")
    if quantidade_total is None:
        print("A quantidade deve ser um numero inteiro.")
        return

    if quantidade_total <= 0:
        print("A quantidade total de exemplares deve ser maior que zero.")
        return

    novo_livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "categoria": categoria,
        "quantidade_total": quantidade_total,
        "quantidade_disponivel": quantidade_total
    }
    livros.append(novo_livro)
    print("Livro cadastrado com sucesso.")


# Realiza o cadastro de um novo usuario, validando as regras de negocio.
# Nao recebe parametros e nao tem retorno. Os dados vao para a lista global.
def cadastrar_usuario():
    print()
    print("--- Cadastro de usuario ---")

    codigo = ler_texto("Codigo do usuario: ")
    if codigo == "":
        print("O codigo do usuario e obrigatorio.")
        return

    if buscar_usuario(usuarios, codigo) is not None:
        print("Ja existe um usuario cadastrado com esse codigo.")
        return

    nome = ler_texto("Nome completo: ")
    if nome == "":
        print("O nome deve ser informado obrigatoriamente.")
        return

    tipo = ler_texto("Tipo de usuario (estudante, professor ou funcionario): ")
    tipo = normalizar_tipo(tipo)
    if tipo not in TIPOS_VALIDOS:
        print("Tipo invalido. Use estudante, professor ou funcionario.")
        return

    curso_setor = ler_texto("Curso ou setor: ")
    if curso_setor == "":
        print("O curso ou setor deve ser informado.")
        return

    novo_usuario = {
        "codigo": codigo,
        "nome": nome,
        "tipo": tipo,
        "curso_setor": curso_setor,
        "emprestimos_realizados": 0
    }
    usuarios.append(novo_usuario)
    print("Usuario cadastrado com sucesso.")


# Exibe todos os livros cadastrados.
# Nao recebe parametros e nao tem retorno.
def listar_livros():
    print()
    print("--- Livros cadastrados ---")

    if len(livros) == 0:
        print("Nao ha livros cadastrados no momento.")
        return

    for livro in livros:
        print("Codigo:", livro["codigo"])
        print("Titulo:", livro["titulo"])
        print("Autor:", livro["autor"])
        print("Categoria:", livro["categoria"])
        print("Quantidade total:", livro["quantidade_total"])
        print("Quantidade disponivel:", livro["quantidade_disponivel"])
        print("------------------------------")


# Exibe todos os usuarios cadastrados.
# Nao recebe parametros e nao tem retorno.
def listar_usuarios():
    print()
    print("--- Usuarios cadastrados ---")

    if len(usuarios) == 0:
        print("Nao ha usuarios cadastrados no momento.")
        return

    for usuario in usuarios:
        print("Codigo:", usuario["codigo"])
        print("Nome:", usuario["nome"])
        print("Tipo:", usuario["tipo"])
        print("Curso ou setor:", usuario["curso_setor"])
        print("Emprestimos realizados:", usuario["emprestimos_realizados"])
        print("------------------------------")


# Procura um emprestimo ativo daquele usuario e daquele livro.
# Parametros: codigo do usuario e codigo do livro.
# Retorno: o emprestimo encontrado ou None.
def localizar_emprestimo(codigo_usuario, codigo_livro):
    for emprestimo in emprestimos:
        if emprestimo["codigo_usuario"] == codigo_usuario and emprestimo["codigo_livro"] == codigo_livro:
            return emprestimo
    return None


# Registra o emprestimo de um livro, se houver exemplar disponivel.
# Nao recebe parametros e nao tem retorno.
def realizar_emprestimo():
    print()
    print("--- Realizar emprestimo ---")

    codigo_usuario = ler_texto("Codigo do usuario: ")
    usuario = buscar_usuario(usuarios, codigo_usuario)
    if usuario is None:
        print("Nao foi encontrado um usuario com o codigo informado.")
        return

    codigo_livro = ler_texto("Codigo do livro: ")
    livro = buscar_livro(livros, codigo_livro)
    if livro is None:
        print("Nao foi encontrado um livro com o codigo informado.")
        return

    if livro["quantidade_disponivel"] <= 0:
        print("Nao ha exemplares disponiveis para emprestimo.")
        return

    dias = ler_inteiro("Quantidade de dias de emprestimo: ")
    if dias is None:
        print("A quantidade de dias deve ser um numero inteiro.")
        return

    if dias <= 0:
        print("A quantidade de dias deve ser um numero inteiro positivo.")
        return

    livro["quantidade_disponivel"] = livro["quantidade_disponivel"] - 1
    usuario["emprestimos_realizados"] = usuario["emprestimos_realizados"] + 1

    novo_emprestimo = {
        "codigo_usuario": codigo_usuario,
        "codigo_livro": codigo_livro,
        "dias": dias
    }
    emprestimos.append(novo_emprestimo)

    registro_historico = {
        "codigo_usuario": codigo_usuario,
        "codigo_livro": codigo_livro,
        "dias": dias
    }
    historico_emprestimos.append(registro_historico)
    print("Emprestimo registrado com sucesso. Prazo de", dias, "dia(s).")


# Registra a devolucao de um livro, se existir emprestimo correspondente.
# Nao recebe parametros e nao tem retorno.
def realizar_devolucao():
    global emprestimos

    print()
    print("--- Realizar devolucao ---")

    codigo_usuario = ler_texto("Codigo do usuario: ")
    codigo_livro = ler_texto("Codigo do livro: ")

    emprestimo = localizar_emprestimo(codigo_usuario, codigo_livro)
    if emprestimo is None:
        print("Nao existe emprestimo ativo correspondente a esse usuario e livro.")
        return

    livro = buscar_livro(livros, codigo_livro)
    if livro is not None:
        livro["quantidade_disponivel"] = livro["quantidade_disponivel"] + 1

    emprestimos = lista_sem_item(emprestimos, emprestimo)

    registro_devolucao = {
        "codigo_usuario": codigo_usuario,
        "codigo_livro": codigo_livro
    }
    devolucoes.append(registro_devolucao)
    print("Devolucao registrada com sucesso.")


# Exibe a situacao de um livro a partir do codigo informado.
# Nao recebe parametros e nao tem retorno.
def consultar_livro():
    print()
    print("--- Consultar situacao de um livro ---")

    codigo = ler_texto("Codigo do livro: ")
    livro = buscar_livro(livros, codigo)

    if livro is None:
        print("Nao existe um livro cadastrado com o codigo informado.")
        return

    exibir_situacao_livro(livro)


# Mostra os dados e a situacao de um livro ja localizado.
# Parametro: o livro que deve ser exibido. Nao tem retorno.
def exibir_situacao_livro(livro):
    exemplares_emprestados = livro["quantidade_total"] - livro["quantidade_disponivel"]

    print("Codigo:", livro["codigo"])
    print("Titulo:", livro["titulo"])
    print("Autor:", livro["autor"])
    print("Categoria:", livro["categoria"])
    print("Total de exemplares:", livro["quantidade_total"])
    print("Exemplares disponiveis:", livro["quantidade_disponivel"])
    print("Exemplares emprestados:", exemplares_emprestados)


# Gera os indicadores basicos da etapa 1.
# Nao recebe parametros e nao tem retorno.
def resumo_biblioteca():
    print()
    print("--- Resumo da biblioteca ---")

    total_livros = len(livros)
    total_usuarios = len(usuarios)
    total_emprestimos_ativos = len(emprestimos)
    total_disponiveis = somar_disponiveis(livros, 0)
    total_emprestados = somar_emprestados(livros, 0)

    print("Quantidade total de livros cadastrados:", total_livros)
    print("Quantidade total de usuarios cadastrados:", total_usuarios)
    print("Quantidade total de emprestimos ativos:", total_emprestimos_ativos)
    print("Quantidade total de exemplares disponiveis:", total_disponiveis)
    print("Quantidade total de exemplares emprestados:", total_emprestados)


# Altera os dados de um livro ja cadastrado. O codigo nao pode ser alterado.
# Nao recebe parametros e nao tem retorno.
def alterar_livro():
    print()
    print("--- Alterar cadastro de livro ---")

    codigo = ler_texto("Codigo do livro: ")
    livro = buscar_livro(livros, codigo)
    if livro is None:
        print("Nao existe um livro cadastrado com o codigo informado.")
        return

    print("O codigo do livro nao pode ser alterado:", livro["codigo"])
    print("Titulo atual:", livro["titulo"])
    novo_titulo = ler_texto("Novo titulo (pressione Enter para manter): ")
    print("Autor atual:", livro["autor"])
    novo_autor = ler_texto("Novo autor (pressione Enter para manter): ")
    print("Categoria atual:", livro["categoria"])
    nova_categoria = ler_texto("Nova categoria (pressione Enter para manter): ")
    print("Quantidade total atual:", livro["quantidade_total"])
    nova_quantidade_texto = input("Nova quantidade total (pressione Enter para manter): ")

    if novo_titulo == "":
        novo_titulo = livro["titulo"]

    if novo_autor == "":
        novo_autor = livro["autor"]

    if nova_categoria == "":
        nova_categoria = livro["categoria"]

    if nova_quantidade_texto == "":
        nova_quantidade = livro["quantidade_total"]
        nova_disponivel = livro["quantidade_disponivel"]
    else:
        if texto_e_inteiro(nova_quantidade_texto) == False:
            print("A quantidade deve ser um numero inteiro.")
            return

        nova_quantidade = int(nova_quantidade_texto)

        if nova_quantidade <= 0:
            print("A quantidade total de exemplares deve ser maior que zero.")
            return

        exemplares_emprestados = livro["quantidade_total"] - livro["quantidade_disponivel"]
        if nova_quantidade < exemplares_emprestados:
            print("A quantidade total nao pode ser menor do que os exemplares atualmente emprestados.")
            return

        nova_disponivel = nova_quantidade - exemplares_emprestados

    livro["titulo"] = novo_titulo
    livro["autor"] = novo_autor
    livro["categoria"] = nova_categoria
    livro["quantidade_total"] = nova_quantidade
    livro["quantidade_disponivel"] = nova_disponivel
    print("Cadastro do livro atualizado com sucesso.")


# Altera os dados de um usuario ja cadastrado. O codigo nao pode ser alterado.
# Nao recebe parametros e nao tem retorno.
def alterar_usuario():
    print()
    print("--- Alterar cadastro de usuario ---")

    codigo = ler_texto("Codigo do usuario: ")
    usuario = buscar_usuario(usuarios, codigo)
    if usuario is None:
        print("Nao foi encontrado um usuario com o codigo informado.")
        return

    print("O codigo do usuario nao pode ser alterado:", usuario["codigo"])
    print("Nome atual:", usuario["nome"])
    novo_nome = ler_texto("Novo nome (pressione Enter para manter): ")
    print("Tipo atual:", usuario["tipo"])
    novo_tipo_texto = ler_texto("Novo tipo (pressione Enter para manter): ")
    print("Curso ou setor atual:", usuario["curso_setor"])
    novo_curso = ler_texto("Novo curso ou setor (pressione Enter para manter): ")

    if novo_nome == "":
        novo_nome = usuario["nome"]

    if novo_tipo_texto == "":
        novo_tipo = usuario["tipo"]
    else:
        novo_tipo = normalizar_tipo(novo_tipo_texto)
        if novo_tipo not in TIPOS_VALIDOS:
            print("Tipo invalido. Use estudante, professor ou funcionario.")
            return

    if novo_curso == "":
        novo_curso = usuario["curso_setor"]

    usuario["nome"] = novo_nome
    usuario["tipo"] = novo_tipo
    usuario["curso_setor"] = novo_curso
    print("Cadastro do usuario atualizado com sucesso.")


# Exclui um livro, se nao houver emprestimo ativo e depois da confirmacao.
# Nao recebe parametros e nao tem retorno.
def excluir_livro():
    global livros

    print()
    print("--- Excluir livro ---")

    codigo = ler_texto("Codigo do livro: ")
    livro = buscar_livro(livros, codigo)
    if livro is None:
        print("Nao existe um livro cadastrado com o codigo informado.")
        return

    if livro_tem_emprestimo_ativo(codigo):
        print("Nao e possivel excluir o livro porque existem emprestimos ativos.")
        return

    if confirmar_exclusao("Confirma a exclusao deste livro? (s/n): ") == False:
        print("Exclusao cancelada.")
        return

    livros = lista_sem_item(livros, livro)
    print("Livro excluido com sucesso.")


# Exclui um usuario, se nao houver emprestimo ativo e depois da confirmacao.
# Nao recebe parametros e nao tem retorno.
def excluir_usuario():
    global usuarios

    print()
    print("--- Excluir usuario ---")

    codigo = ler_texto("Codigo do usuario: ")
    usuario = buscar_usuario(usuarios, codigo)
    if usuario is None:
        print("Nao foi encontrado um usuario com o codigo informado.")
        return

    if usuario_tem_emprestimo_ativo(codigo):
        print("Nao e possivel excluir o usuario porque existem emprestimos ativos.")
        return

    if confirmar_exclusao("Confirma a exclusao deste usuario? (s/n): ") == False:
        print("Exclusao cancelada.")
        return

    usuarios = lista_sem_item(usuarios, usuario)
    print("Usuario excluido com sucesso.")


# Constroi a matriz de movimentacao com listas aninhadas.
# Cada linha e um usuario e cada coluna e um livro.
# O valor da posicao e quantas vezes aquele usuario pegou aquele livro.
# Retorno: a matriz e as listas auxiliares de codigos.
def montar_matriz_movimentacao():
    lista_codigos_usuarios = []
    for usuario in usuarios:
        lista_codigos_usuarios.append(usuario["codigo"])

    lista_codigos_livros = []
    for livro in livros:
        lista_codigos_livros.append(livro["codigo"])

    matriz = []
    for i in range(len(lista_codigos_usuarios)):
        linha = []
        for j in range(len(lista_codigos_livros)):
            linha.append(0)
        matriz.append(linha)

    for registro in historico_emprestimos:
        linha_indice = -1
        coluna_indice = -1

        for i in range(len(lista_codigos_usuarios)):
            if lista_codigos_usuarios[i] == registro["codigo_usuario"]:
                linha_indice = i

        for j in range(len(lista_codigos_livros)):
            if lista_codigos_livros[j] == registro["codigo_livro"]:
                coluna_indice = j

        if linha_indice >= 0 and coluna_indice >= 0:
            matriz[linha_indice][coluna_indice] = matriz[linha_indice][coluna_indice] + 1

    return matriz, lista_codigos_usuarios, lista_codigos_livros


# Mostra a matriz de movimentacao, com totais por linha e por coluna.
# Nao recebe parametros e nao tem retorno.
def visualizar_matriz_movimentacao():
    print()
    print("--- Matriz de movimentacao ---")

    if len(usuarios) == 0 or len(livros) == 0:
        print("Nao ha dados suficientes para montar a matriz de movimentacao.")
        return

    matriz, lista_codigos_usuarios, lista_codigos_livros = montar_matriz_movimentacao()

    print("Linhas = usuarios | Colunas = livros")
    print("Legenda das colunas:")
    for livro in livros:
        print(livro["codigo"], "-", livro["titulo"])
    print()

    cabecalho = "Usuario"
    for codigo_livro in lista_codigos_livros:
        cabecalho = cabecalho + "\t" + codigo_livro
    cabecalho = cabecalho + "\tTotal"
    print(cabecalho)

    totais_colunas = []
    for j in range(len(lista_codigos_livros)):
        totais_colunas.append(0)

    total_geral = 0
    for i in range(len(matriz)):
        total_linha = 0
        linha_texto = lista_codigos_usuarios[i]
        for j in range(len(matriz[i])):
            valor = matriz[i][j]
            total_linha = total_linha + valor
            totais_colunas[j] = totais_colunas[j] + valor
            linha_texto = linha_texto + "\t" + str(valor)
        total_geral = total_geral + total_linha
        linha_texto = linha_texto + "\t" + str(total_linha)
        print(linha_texto)

    linha_total = "Total"
    for j in range(len(totais_colunas)):
        linha_total = linha_total + "\t" + str(totais_colunas[j])
    linha_total = linha_total + "\t" + str(total_geral)
    print(linha_total)


# Encontra o livro com mais emprestimos no historico.
# Se empatar, fica o titulo que vem primeiro na ordem alfabetica.
# Retorno: o livro e a quantidade, ou None e 0 se ninguem emprestou.
def encontrar_livro_mais_emprestado():
    escolhido = None
    maior_quantidade = 0

    for livro in livros:
        quantidade = contar_emprestimos_livro(livro["codigo"])
        if quantidade > 0:
            if escolhido is None:
                escolhido = livro
                maior_quantidade = quantidade
            elif quantidade > maior_quantidade:
                escolhido = livro
                maior_quantidade = quantidade
            elif quantidade == maior_quantidade:
                if livro["titulo"] < escolhido["titulo"]:
                    escolhido = livro
                    maior_quantidade = quantidade

    return escolhido, maior_quantidade


# Encontra o livro menos emprestado, so entre os que tiveram emprestimo.
# Se empatar, fica o titulo que vem primeiro na ordem alfabetica.
# Retorno: o livro e a quantidade, ou None e 0 se ninguem emprestou.
def encontrar_livro_menos_emprestado():
    escolhido = None
    menor_quantidade = 0

    for livro in livros:
        quantidade = contar_emprestimos_livro(livro["codigo"])
        if quantidade > 0:
            if escolhido is None:
                escolhido = livro
                menor_quantidade = quantidade
            elif quantidade < menor_quantidade:
                escolhido = livro
                menor_quantidade = quantidade
            elif quantidade == menor_quantidade:
                if livro["titulo"] < escolhido["titulo"]:
                    escolhido = livro
                    menor_quantidade = quantidade

    return escolhido, menor_quantidade


# Encontra o usuario que mais realizou emprestimos.
# Se empatar, fica o nome que vem primeiro na ordem alfabetica.
# Retorno: o usuario e a quantidade, ou None e 0 se ninguem emprestou.
def encontrar_usuario_mais_emprestimos():
    escolhido = None
    maior_quantidade = 0

    for usuario in usuarios:
        quantidade = contar_emprestimos_usuario(usuario["codigo"])
        if quantidade > 0:
            if escolhido is None:
                escolhido = usuario
                maior_quantidade = quantidade
            elif quantidade > maior_quantidade:
                escolhido = usuario
                maior_quantidade = quantidade
            elif quantidade == maior_quantidade:
                if usuario["nome"] < escolhido["nome"]:
                    escolhido = usuario
                    maior_quantidade = quantidade

    return escolhido, maior_quantidade


# Gera a analise estatistica de uso da biblioteca.
# Nao recebe parametros e nao tem retorno.
def consultar_analise_estatistica():
    print()
    print("--- Analise estatistica de uso ---")

    lista_valores = montar_lista_quantidades_por_livro()
    total_realizados = somar_emprestimos_recursivo(lista_valores, 0)

    if len(historico_emprestimos) > total_realizados:
        total_realizados = len(historico_emprestimos)

    print("Total de emprestimos realizados:", total_realizados)

    if len(usuarios) == 0:
        print("Media de emprestimos por usuario: nao ha usuarios cadastrados.")
    else:
        media_usuario = total_realizados / len(usuarios)
        print("Media de emprestimos por usuario:", media_usuario)

    if len(livros) == 0:
        print("Media de emprestimos por livro: nao ha livros cadastrados.")
    else:
        media_livro = total_realizados / len(livros)
        print("Media de emprestimos por livro:", media_livro)

    if total_realizados == 0:
        print("Livro mais emprestado: nao ha emprestimos registrados.")
        print("Livro menos emprestado: nao ha emprestimos registrados.")
        print("Usuario que mais realizou emprestimos: nao ha emprestimos registrados.")
    else:
        livro_mais, qtd_mais = encontrar_livro_mais_emprestado()
        livro_menos, qtd_menos = encontrar_livro_menos_emprestado()
        usuario_mais, qtd_usuario = encontrar_usuario_mais_emprestimos()

        if livro_mais is None:
            print("Livro mais emprestado: nao ha emprestimos registrados.")
        else:
            print("Livro mais emprestado:", livro_mais["titulo"], "-", qtd_mais, "emprestimo(s)")

        if livro_menos is None:
            print("Livro menos emprestado: nao ha emprestimos registrados.")
        else:
            print("Livro menos emprestado (com ao menos um emprestimo):", livro_menos["titulo"], "-", qtd_menos, "emprestimo(s)")

        if usuario_mais is None:
            print("Usuario que mais realizou emprestimos: nao ha emprestimos registrados.")
        else:
            print("Usuario que mais realizou emprestimos:", usuario_mais["nome"], "-", qtd_usuario, "emprestimo(s)")

    total_exemplares = somar_total_exemplares()
    if total_exemplares == 0:
        print("Percentual de livros atualmente disponiveis: nao ha exemplares cadastrados.")
        print("Percentual de livros atualmente emprestados: nao ha exemplares cadastrados.")
    else:
        total_disponiveis = somar_disponiveis(livros, 0)
        total_emprestados = somar_emprestados(livros, 0)
        perc_disponiveis = (total_disponiveis / total_exemplares) * 100
        perc_emprestados = (total_emprestados / total_exemplares) * 100
        print("Percentual de livros atualmente disponiveis:", perc_disponiveis, "%")
        print("Percentual de livros atualmente emprestados:", perc_emprestados, "%")


# Ordena uma copia da lista do ranking, sem mexer nos dados originais.
# Criterio: quantidade de emprestimos (maior primeiro).
# Se empatar, usa o titulo em ordem alfabetica.
# Parametro: lista de itens do ranking. Retorno: a lista ja ordenada.
def ordenar_ranking(lista_itens):
    ranking = []
    for item in lista_itens:
        ranking.append(item)

    n = len(ranking)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            quantidade_atual = ranking[j]["quantidade"]
            quantidade_proxima = ranking[j + 1]["quantidade"]
            titulo_atual = ranking[j]["titulo"]
            titulo_proximo = ranking[j + 1]["titulo"]

            precisa_trocar = False
            if quantidade_atual < quantidade_proxima:
                precisa_trocar = True
            elif quantidade_atual == quantidade_proxima and titulo_atual > titulo_proximo:
                precisa_trocar = True

            if precisa_trocar:
                auxiliar = ranking[j]
                ranking[j] = ranking[j + 1]
                ranking[j + 1] = auxiliar

    return ranking


# Gera o ranking dos livros mais emprestados, com desempate alfabetico.
# Nao recebe parametros e nao tem retorno.
def consultar_ranking_livros():
    print()
    print("--- Ranking de livros mais emprestados ---")

    if len(livros) == 0:
        print("Nao ha livros cadastrados no momento.")
        return

    lista_itens = []
    for livro in livros:
        item = {
            "codigo": livro["codigo"],
            "titulo": livro["titulo"],
            "autor": livro["autor"],
            "quantidade": contar_emprestimos_livro(livro["codigo"])
        }
        lista_itens.append(item)

    ranking = ordenar_ranking(lista_itens)

    posicao = 1
    for item in ranking:
        print("Posicao:", posicao)
        print("Codigo:", item["codigo"])
        print("Titulo:", item["titulo"])
        print("Autor:", item["autor"])
        print("Quantidade de emprestimos realizados:", item["quantidade"])
        print("------------------------------")
        posicao = posicao + 1


# Executa a consulta de um livro usando a funcao buscar_livro_recursivo.
# Nao recebe parametros e nao tem retorno.
def realizar_busca_recursiva():
    print()
    print("--- Busca recursiva de livro ---")

    codigo = ler_texto("Codigo do livro: ")
    livro = buscar_livro_recursivo(livros, codigo, 0)

    if livro is None:
        print("Busca recursiva: nenhum livro foi encontrado (None).")
        return

    print("Busca recursiva: livro encontrado.")
    exibir_situacao_livro(livro)


# Mostra a soma recursiva das quantidades de emprestimos de cada livro.
# Nao recebe parametros e nao tem retorno.
def consultar_soma_recursiva():
    print()
    print("--- Soma recursiva de emprestimos ---")

    if len(livros) == 0:
        lista_valores = []
        total = somar_emprestimos_recursivo(lista_valores, 0)
        print("Nao ha livros cadastrados. Soma recursiva:", total)
        return

    lista_valores = montar_lista_quantidades_por_livro()
    print("Quantidades de emprestimos por livro:")
    indice = 0
    for livro in livros:
        print(livro["codigo"], "-", livro["titulo"] + ":", lista_valores[indice])
        indice = indice + 1

    total = somar_emprestimos_recursivo(lista_valores, 0)
    print("Soma recursiva dos emprestimos:", total)


# Monta uma lista com a quantidade de livros de cada categoria.
# Retorno: lista de itens com o nome da categoria e a quantidade.
def contar_livros_por_categoria():
    lista_categorias = []

    for livro in livros:
        categoria = livro["categoria"]
        encontrada = False
        for item in lista_categorias:
            if item["categoria"] == categoria:
                item["quantidade"] = item["quantidade"] + 1
                encontrada = True
        if encontrada == False:
            novo_item = {
                "categoria": categoria,
                "quantidade": 1
            }
            lista_categorias.append(novo_item)

    n = len(lista_categorias)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            q1 = lista_categorias[j]["quantidade"]
            q2 = lista_categorias[j + 1]["quantidade"]
            n1 = lista_categorias[j]["categoria"]
            n2 = lista_categorias[j + 1]["categoria"]
            if q1 < q2 or (q1 == q2 and n1 > n2):
                auxiliar = lista_categorias[j]
                lista_categorias[j] = lista_categorias[j + 1]
                lista_categorias[j + 1] = auxiliar

    return lista_categorias


# Gera o relatorio final consolidado da biblioteca.
# Nao recebe parametros e nao tem retorno.
def gerar_relatorio_consolidado():
    print()
    print("--- Relatorio consolidado ---")

    total_livros = len(livros)
    total_usuarios = len(usuarios)
    total_realizados = len(historico_emprestimos)
    total_ativos = len(emprestimos)
    total_devolucoes = len(devolucoes)

    print("Total de livros cadastrados:", total_livros)
    print("Total de usuarios cadastrados:", total_usuarios)
    print("Total de emprestimos realizados:", total_realizados)
    print("Total de emprestimos ativos:", total_ativos)
    print("Total de devolucoes realizadas:", total_devolucoes)

    if total_realizados == 0:
        print("Livro mais emprestado: nao ha emprestimos registrados.")
        print("Usuario que mais utilizou a biblioteca: nao ha emprestimos registrados.")
    else:
        livro_mais, qtd_mais = encontrar_livro_mais_emprestado()
        usuario_mais, qtd_usuario = encontrar_usuario_mais_emprestimos()

        if livro_mais is None:
            print("Livro mais emprestado: nao ha emprestimos registrados.")
        else:
            print("Livro mais emprestado:", livro_mais["titulo"], "-", qtd_mais, "emprestimo(s)")

        if usuario_mais is None:
            print("Usuario que mais utilizou a biblioteca: nao ha emprestimos registrados.")
        else:
            print("Usuario que mais utilizou a biblioteca:", usuario_mais["nome"], "-", qtd_usuario, "emprestimo(s)")

    lista_categorias = contar_livros_por_categoria()
    if len(lista_categorias) == 0:
        print("Categoria com maior quantidade de livros: nao ha livros cadastrados.")
        print("Quantidade de livros por categoria: nao ha livros cadastrados.")
    else:
        print("Quantidade de livros por categoria:")
        for item in lista_categorias:
            print("-", item["categoria"] + ":", item["quantidade"])
        maior = lista_categorias[0]
        print("Categoria com maior quantidade de livros:", maior["categoria"], "-", maior["quantidade"], "livro(s)")

    total_exemplares = somar_total_exemplares()
    if total_exemplares == 0:
        print("Percentual de utilizacao do acervo: nao ha exemplares cadastrados.")
    else:
        total_emprestados = somar_emprestados(livros, 0)
        percentual = (total_emprestados / total_exemplares) * 100
        print("Percentual de utilizacao do acervo:", percentual, "%")


# Funcao principal: mantem o menu ativo ate o usuario escolher a opcao 0.
# Nao recebe parametros e nao tem retorno.
def main():
    executando = True

    while executando:
        opcao = exibir_menu()

        match opcao:
            case "1":
                cadastrar_livro()
            case "2":
                cadastrar_usuario()
            case "3":
                listar_livros()
            case "4":
                listar_usuarios()
            case "5":
                realizar_emprestimo()
            case "6":
                realizar_devolucao()
            case "7":
                consultar_livro()
            case "8":
                resumo_biblioteca()
            case "9":
                alterar_livro()
            case "10":
                alterar_usuario()
            case "11":
                excluir_livro()
            case "12":
                excluir_usuario()
            case "13":
                visualizar_matriz_movimentacao()
            case "14":
                consultar_analise_estatistica()
            case "15":
                consultar_ranking_livros()
            case "16":
                realizar_busca_recursiva()
            case "17":
                consultar_soma_recursiva()
            case "18":
                gerar_relatorio_consolidado()
            case "0":
                print("Encerrando a aplicacao.")
                executando = False
            case _:
                print("Opcao invalida. Informe um numero entre 0 e 18.")


if __name__ == "__main__":
    main()
