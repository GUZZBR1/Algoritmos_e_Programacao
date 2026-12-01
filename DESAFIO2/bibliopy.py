"""BiblioPy: protótipo de gerenciamento de uma biblioteca em modo texto.

Os dados ficam em listas durante a execução, conforme o enunciado. Para
executar, use Python 3.10 ou superior por causa do match ... case.
"""

# Cada livro e usuário é guardado como um dicionário dentro destas listas.
# A lista de empréstimos guarda o histórico; devolver um livro apenas muda
# o campo "ativo" para False.
livros = []
usuarios = []
emprestimos = []

TIPOS_USUARIO = {
    "estudante": "Estudante",
    "professor": "Professor",
    "funcionário": "Funcionário",
    "funcionario": "Funcionário",
}


def exibir_menu():
    """Mostra as opções disponíveis no programa."""
    print("\n========== BIBLIOPY ==========")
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


def ler_texto(mensagem):
    """Lê um texto obrigatório, repetindo a pergunta se estiver vazio."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Este campo não pode ficar vazio.")


def ler_inteiro(mensagem, minimo=None):
    """Lê um número inteiro e, quando informado, verifica seu valor mínimo."""
    while True:
        try:
            numero = int(input(mensagem))
            if minimo is not None and numero < minimo:
                print(f"Informe um número maior ou igual a {minimo}.")
            else:
                return numero
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")


def ler_tipo_usuario():
    """Lê um dos tipos de usuário permitidos pela atividade."""
    while True:
        tipo_digitado = ler_texto(
            "Tipo de usuário (estudante, professor ou funcionário): "
        ).casefold()
        if tipo_digitado in TIPOS_USUARIO:
            return TIPOS_USUARIO[tipo_digitado]
        print("Tipo inválido. Escolha estudante, professor ou funcionário.")


def confirmar(mensagem):
    """Retorna True se a resposta para a confirmação for sim."""
    while True:
        resposta = input(mensagem + " (s/n): ").strip().casefold()
        if resposta in ("s", "sim"):
            return True
        if resposta in ("n", "não", "nao"):
            return False
        print("Responda com s ou n.")


def buscar_livro(codigo):
    """Procura um livro pelo código usando um laço."""
    for livro in livros:
        if livro["codigo"].casefold() == codigo.casefold():
            return livro
    return None


def buscar_usuario(codigo):
    """Procura um usuário pelo código usando um laço."""
    for usuario in usuarios:
        if usuario["codigo"].casefold() == codigo.casefold():
            return usuario
    return None


def codigo_livro_no_historico(codigo):
    """Verifica se um código de livro aparece em empréstimos antigos."""
    for emprestimo in emprestimos:
        if emprestimo["livro"].casefold() == codigo.casefold():
            return True
    return False


def codigo_usuario_no_historico(codigo):
    """Verifica se um código de usuário aparece em empréstimos antigos."""
    for emprestimo in emprestimos:
        if emprestimo["usuario"].casefold() == codigo.casefold():
            return True
    return False


def contar_emprestimos_livro(codigo_livro, somente_ativos=False):
    """Conta no histórico os empréstimos de um livro."""
    quantidade = 0
    for emprestimo in emprestimos:
        mesmo_livro = emprestimo["livro"].casefold() == codigo_livro.casefold()
        esta_ativo = emprestimo["ativo"]
        if mesmo_livro and (not somente_ativos or esta_ativo):
            quantidade += 1
    return quantidade


def contar_emprestimos_usuario(codigo_usuario, somente_ativos=False):
    """Conta no histórico os empréstimos feitos por um usuário."""
    quantidade = 0
    for emprestimo in emprestimos:
        mesmo_usuario = (
            emprestimo["usuario"].casefold() == codigo_usuario.casefold()
        )
        esta_ativo = emprestimo["ativo"]
        if mesmo_usuario and (not somente_ativos or esta_ativo):
            quantidade += 1
    return quantidade


def cadastrar_livro():
    """Pede os dados de um livro e adiciona o cadastro à lista."""
    codigo = ler_texto("Código do livro: ")
    if buscar_livro(codigo) is not None:
        print("Já existe um livro com esse código.")
        return
    if codigo_livro_no_historico(codigo):
        print("Esse código aparece no histórico e não pode ser reutilizado.")
        return

    titulo = ler_texto("Título: ")
    autor = ler_texto("Autor: ")
    categoria = ler_texto("Categoria: ")
    quantidade = ler_inteiro("Quantidade de exemplares: ", 1)

    livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "categoria": categoria,
        "total": quantidade,
        "disponiveis": quantidade,
    }
    livros.append(livro)
    print("Livro cadastrado com sucesso.")


def cadastrar_usuario():
    """Pede os dados de um usuário e adiciona o cadastro à lista."""
    codigo = ler_texto("Código do usuário: ")
    if buscar_usuario(codigo) is not None:
        print("Já existe um usuário com esse código.")
        return
    if codigo_usuario_no_historico(codigo):
        print("Esse código aparece no histórico e não pode ser reutilizado.")
        return

    nome = ler_texto("Nome completo: ")
    tipo = ler_tipo_usuario()
    curso_setor = ler_texto("Curso ou setor: ")

    usuario = {
        "codigo": codigo,
        "nome": nome,
        "tipo": tipo,
        "curso_setor": curso_setor,
    }
    usuarios.append(usuario)
    print("Usuário cadastrado com sucesso.")


def listar_livros():
    """Mostra os dados de todos os livros cadastrados."""
    if not livros:
        print("Ainda não há livros cadastrados.")
        return

    print("\n--- LIVROS CADASTRADOS ---")
    for livro in livros:
        print(f"Código: {livro['codigo']}")
        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Categoria: {livro['categoria']}")
        print(f"Exemplares: {livro['total']} (disponíveis: {livro['disponiveis']})")
        print("-" * 40)


def listar_usuarios():
    """Mostra os dados de todos os usuários cadastrados."""
    if not usuarios:
        print("Ainda não há usuários cadastrados.")
        return

    print("\n--- USUÁRIOS CADASTRADOS ---")
    for usuario in usuarios:
        print(f"Código: {usuario['codigo']}")
        print(f"Nome: {usuario['nome']}")
        print(f"Tipo: {usuario['tipo']}")
        print(f"Curso/setor: {usuario['curso_setor']}")
        print(f"Empréstimos realizados: {contar_emprestimos_usuario(usuario['codigo'])}")
        print("-" * 40)


def realizar_emprestimo():
    """Valida e registra um empréstimo de um exemplar."""
    codigo_usuario = ler_texto("Código do usuário: ")
    usuario = buscar_usuario(codigo_usuario)
    if usuario is None:
        print("Usuário não encontrado.")
        return

    codigo_livro = ler_texto("Código do livro: ")
    livro = buscar_livro(codigo_livro)
    if livro is None:
        print("Livro não encontrado.")
        return
    if livro["disponiveis"] < 1:
        print("Não há exemplares disponíveis para empréstimo.")
        return

    dias = ler_inteiro("Quantidade de dias para o empréstimo: ", 1)
    emprestimos.append(
        {
            "usuario": usuario["codigo"],
            "livro": livro["codigo"],
            "dias": dias,
            "ativo": True,
        }
    )
    livro["disponiveis"] -= 1
    print("Empréstimo registrado com sucesso.")


def realizar_devolucao():
    """Encerra um empréstimo ativo e devolve um exemplar ao acervo."""
    codigo_usuario = ler_texto("Código do usuário: ")
    if buscar_usuario(codigo_usuario) is None:
        print("Usuário não encontrado.")
        return

    codigo_livro = ler_texto("Código do livro: ")
    livro = buscar_livro(codigo_livro)
    if livro is None:
        print("Livro não encontrado.")
        return

    for emprestimo in emprestimos:
        mesmo_usuario = emprestimo["usuario"].casefold() == codigo_usuario.casefold()
        mesmo_livro = emprestimo["livro"].casefold() == codigo_livro.casefold()
        if mesmo_usuario and mesmo_livro and emprestimo["ativo"]:
            emprestimo["ativo"] = False
            livro["disponiveis"] += 1
            print("Devolução registrada com sucesso.")
            return

    print("Não foi encontrado empréstimo ativo para esse usuário e livro.")


def consultar_livro():
    """Exibe a situação atual de um livro."""
    codigo = ler_texto("Código do livro: ")
    livro = buscar_livro(codigo)
    if livro is None:
        print("Livro não encontrado.")
        return

    emprestados = contar_emprestimos_livro(livro["codigo"], somente_ativos=True)
    print(f"Código: {livro['codigo']}")
    print(f"Título: {livro['titulo']}")
    print(f"Autor: {livro['autor']}")
    print(f"Categoria: {livro['categoria']}")
    print(f"Exemplares totais: {livro['total']}")
    print(f"Exemplares disponíveis: {livro['disponiveis']}")
    print(f"Exemplares emprestados: {emprestados}")


def resumo_biblioteca():
    """Calcula e mostra os indicadores básicos da biblioteca."""
    emprestimos_ativos = 0
    for emprestimo in emprestimos:
        if emprestimo["ativo"]:
            emprestimos_ativos += 1

    exemplares_disponiveis = 0
    for livro in livros:
        exemplares_disponiveis += livro["disponiveis"]

    exemplares_emprestados = emprestimos_ativos
    print("\n--- RESUMO DA BIBLIOTECA ---")
    print(f"Livros cadastrados: {len(livros)}")
    print(f"Usuários cadastrados: {len(usuarios)}")
    print(f"Empréstimos ativos: {emprestimos_ativos}")
    print(f"Exemplares disponíveis: {exemplares_disponiveis}")
    print(f"Exemplares emprestados: {exemplares_emprestados}")


def alterar_livro():
    """Altera os dados descritivos e o total de exemplares de um livro."""
    codigo = ler_texto("Código do livro que deseja alterar: ")
    livro = buscar_livro(codigo)
    if livro is None:
        print("Livro não encontrado.")
        return

    print("Deixe os campos de texto vazios para manter os valores atuais.")
    titulo = input(f"Título [{livro['titulo']}]: ").strip()
    autor = input(f"Autor [{livro['autor']}]: ").strip()
    categoria = input(f"Categoria [{livro['categoria']}]: ").strip()
    if titulo:
        livro["titulo"] = titulo
    if autor:
        livro["autor"] = autor
    if categoria:
        livro["categoria"] = categoria

    emprestados = contar_emprestimos_livro(livro["codigo"], somente_ativos=True)
    novo_total = ler_inteiro(
        f"Novo total de exemplares (mínimo {max(1, emprestados)}): ",
        max(1, emprestados),
    )
    livro["total"] = novo_total
    livro["disponiveis"] = novo_total - emprestados
    print("Cadastro do livro atualizado.")


def alterar_usuario():
    """Altera os dados do usuário sem modificar seu código."""
    codigo = ler_texto("Código do usuário que deseja alterar: ")
    usuario = buscar_usuario(codigo)
    if usuario is None:
        print("Usuário não encontrado.")
        return

    print("Deixe o campo vazio para manter o valor atual.")
    nome = input(f"Nome [{usuario['nome']}]: ").strip()
    curso_setor = input(f"Curso/setor [{usuario['curso_setor']}]: ").strip()
    if nome:
        usuario["nome"] = nome
    if curso_setor:
        usuario["curso_setor"] = curso_setor

    if confirmar("Deseja alterar o tipo de usuário?"):
        usuario["tipo"] = ler_tipo_usuario()
    print("Cadastro do usuário atualizado.")


def excluir_livro():
    """Exclui um livro somente quando ele não possui empréstimos ativos."""
    codigo = ler_texto("Código do livro que deseja excluir: ")
    livro = buscar_livro(codigo)
    if livro is None:
        print("Livro não encontrado.")
        return
    if contar_emprestimos_livro(livro["codigo"], somente_ativos=True) > 0:
        print("O livro não pode ser excluído porque possui empréstimo ativo.")
        return
    if confirmar(f"Confirma a exclusão de '{livro['titulo']}'?"):
        livros.remove(livro)
        print("Livro excluído. O histórico de empréstimos foi mantido.")
    else:
        print("Exclusão cancelada.")


def excluir_usuario():
    """Exclui um usuário somente quando ele não possui empréstimos ativos."""
    codigo = ler_texto("Código do usuário que deseja excluir: ")
    usuario = buscar_usuario(codigo)
    if usuario is None:
        print("Usuário não encontrado.")
        return
    if contar_emprestimos_usuario(usuario["codigo"], somente_ativos=True) > 0:
        print("O usuário não pode ser excluído porque possui empréstimo ativo.")
        return
    if confirmar(f"Confirma a exclusão de '{usuario['nome']}'?"):
        usuarios.remove(usuario)
        print("Usuário excluído. O histórico de empréstimos foi mantido.")
    else:
        print("Exclusão cancelada.")


def construir_matriz_movimentacao():
    """Cria uma matriz histórica: linhas para usuários e colunas para livros.

    A matriz considera empréstimos ativos e devolvidos. Como as linhas e
    colunas representam os cadastros atuais, registros de cadastros excluídos
    continuam no histórico geral, mas não aparecem nesta matriz.
    """
    matriz = [[0 for _ in livros] for _ in usuarios]

    for emprestimo in emprestimos:
        for indice_usuario in range(len(usuarios)):
            if usuarios[indice_usuario]["codigo"].casefold() == emprestimo["usuario"].casefold():
                for indice_livro in range(len(livros)):
                    if livros[indice_livro]["codigo"].casefold() == emprestimo["livro"].casefold():
                        matriz[indice_usuario][indice_livro] += 1
                break

    return matriz


def exibir_matriz_movimentacao():
    """Mostra a matriz e os totais de empréstimos por usuário e por livro."""
    if not usuarios or not livros:
        print("Cadastre pelo menos um usuário e um livro para montar a matriz.")
        return

    matriz = construir_matriz_movimentacao()
    totais_colunas = [0 for _ in livros]

    print("\n--- MATRIZ DE MOVIMENTAÇÃO ---")
    print("Linhas: usuários | Colunas: códigos dos livros")
    print("Usuário".ljust(24), end="")
    for livro in livros:
        print(f"{livro['codigo']:>10}", end="")
    print(f"{'Total':>10}")

    for indice_usuario in range(len(usuarios)):
        usuario = usuarios[indice_usuario]
        identificacao = f"{usuario['nome'][:17]} ({usuario['codigo']})"
        print(identificacao.ljust(24), end="")
        total_linha = 0
        for indice_livro in range(len(livros)):
            quantidade = matriz[indice_usuario][indice_livro]
            print(f"{quantidade:>10}", end="")
            total_linha += quantidade
            totais_colunas[indice_livro] += quantidade
        print(f"{total_linha:>10}")

    print("Total por livro".ljust(24), end="")
    for total_coluna in totais_colunas:
        print(f"{total_coluna:>10}", end="")
    print()


def somar_emprestimos_recursivo(quantidades):
    """Soma uma lista de números usando caso-base e chamada recursiva."""
    if len(quantidades) == 0:
        return 0
    return quantidades[0] + somar_emprestimos_recursivo(quantidades[1:])


def buscar_livro_recursivo(lista_livros, codigo, indice_atual):
    """Procura um livro recursivamente e retorna None quando não o encontra."""
    if indice_atual >= len(lista_livros):
        return None
    if lista_livros[indice_atual]["codigo"].casefold() == codigo.casefold():
        return lista_livros[indice_atual]
    return buscar_livro_recursivo(lista_livros, codigo, indice_atual + 1)


def consultar_analise_estatistica():
    """Calcula totais, médias, destaques e percentuais de uso do acervo."""
    matriz = construir_matriz_movimentacao()
    totais_usuarios = []
    for linha in matriz:
        totais_usuarios.append(somar_emprestimos_recursivo(linha))

    totais_livros = []
    for indice_livro in range(len(livros)):
        coluna = []
        for indice_usuario in range(len(usuarios)):
            coluna.append(matriz[indice_usuario][indice_livro])
        totais_livros.append(somar_emprestimos_recursivo(coluna))

    quantidade_historica = [1 for _ in emprestimos]
    total_realizados = somar_emprestimos_recursivo(quantidade_historica)
    total_por_usuario_atual = somar_emprestimos_recursivo(totais_usuarios)
    total_por_livro_atual = somar_emprestimos_recursivo(totais_livros)

    total_exemplares = 0
    disponiveis = 0
    for livro in livros:
        total_exemplares += livro["total"]
        disponiveis += livro["disponiveis"]
    emprestados = total_exemplares - disponiveis

    media_usuario = 0
    if usuarios:
        media_usuario = total_por_usuario_atual / len(usuarios)
    media_livro = 0
    if livros:
        media_livro = total_por_livro_atual / len(livros)

    print("\n--- ANÁLISE ESTATÍSTICA ---")
    print(f"Total de empréstimos realizados: {total_realizados}")
    print(f"Média por usuário cadastrado atualmente: {media_usuario:.2f}")
    print(f"Média por livro cadastrado atualmente: {media_livro:.2f}")

    livros_com_uso = []
    for indice, livro in enumerate(livros):
        if totais_livros[indice] > 0:
            livros_com_uso.append((livro, totais_livros[indice]))
    livros_com_uso.sort(key=lambda item: (-item[1], item[0]["titulo"].casefold()))

    usuarios_com_uso = []
    for indice, usuario in enumerate(usuarios):
        if totais_usuarios[indice] > 0:
            usuarios_com_uso.append((usuario, totais_usuarios[indice]))
    usuarios_com_uso.sort(key=lambda item: (-item[1], item[0]["nome"].casefold()))

    if livros_com_uso:
        mais_usado = livros_com_uso[0]
        menos_usado = sorted(
            livros_com_uso,
            key=lambda item: (item[1], item[0]["titulo"].casefold()),
        )[0]
        print(f"Livro mais emprestado entre os atuais: {mais_usado[0]['titulo']} ({mais_usado[1]})")
        print(f"Livro menos emprestado com uso entre os atuais: {menos_usado[0]['titulo']} ({menos_usado[1]})")
    else:
        print("Livro mais emprestado: nenhum empréstimo registrado para livros atuais.")
        print("Livro menos emprestado com uso: nenhum.")

    if usuarios_com_uso:
        mais_ativo = usuarios_com_uso[0]
        print(f"Usuário atual com mais empréstimos: {mais_ativo[0]['nome']} ({mais_ativo[1]})")
    else:
        print("Usuário com mais empréstimos: nenhum empréstimo registrado para usuários atuais.")

    percentual_disponivel = 0
    percentual_emprestado = 0
    if total_exemplares > 0:
        percentual_disponivel = disponiveis / total_exemplares * 100
        percentual_emprestado = emprestados / total_exemplares * 100
    print(f"Exemplares disponíveis: {percentual_disponivel:.2f}%")
    print(f"Exemplares emprestados: {percentual_emprestado:.2f}%")


def gerar_ranking_livros():
    """Mostra livros por total de empréstimos, com título como desempate."""
    if not livros:
        print("Não há livros cadastrados para gerar o ranking.")
        return

    ranking = []
    for livro in livros:
        quantidade = contar_emprestimos_livro(livro["codigo"])
        ranking.append((livro, quantidade))
    ranking.sort(key=lambda item: (-item[1], item[0]["titulo"].casefold()))

    print("\n--- RANKING DE LIVROS ---")
    for posicao, item in enumerate(ranking, start=1):
        livro, quantidade = item
        print(
            f"{posicao}. Código: {livro['codigo']} | Título: {livro['titulo']} | "
            f"Autor: {livro['autor']} | Empréstimos: {quantidade}"
        )


def realizar_busca_recursiva():
    """Lê um código e consulta os livros pela função recursiva."""
    codigo = ler_texto("Código do livro que deseja buscar recursivamente: ")
    livro = buscar_livro_recursivo(livros, codigo, 0)
    if livro is None:
        print("Livro não encontrado pela busca recursiva.")
    else:
        print(f"Livro encontrado: {livro['codigo']} - {livro['titulo']} ({livro['autor']})")


def consultar_soma_recursiva():
    """Demonstra a soma recursiva usando o histórico de empréstimos."""
    quantidade_por_emprestimo = [1 for _ in emprestimos]
    total = somar_emprestimos_recursivo(quantidade_por_emprestimo)
    print(f"Soma recursiva dos empréstimos realizados: {total}")


def gerar_relatorio_consolidado():
    """Apresenta os indicadores finais pedidos na segunda etapa."""
    total_realizados = somar_emprestimos_recursivo([1 for _ in emprestimos])
    total_ativos = 0
    total_devolvidos = 0
    for emprestimo in emprestimos:
        if emprestimo["ativo"]:
            total_ativos += 1
        else:
            total_devolvidos += 1

    matriz = construir_matriz_movimentacao()
    totais_livros = []
    for indice_livro in range(len(livros)):
        coluna = []
        for indice_usuario in range(len(usuarios)):
            coluna.append(matriz[indice_usuario][indice_livro])
        totais_livros.append(somar_emprestimos_recursivo(coluna))

    totais_usuarios = []
    for linha in matriz:
        totais_usuarios.append(somar_emprestimos_recursivo(linha))

    livro_destaque = None
    for indice, livro in enumerate(livros):
        quantidade = totais_livros[indice]
        if quantidade > 0:
            candidato = (livro, quantidade)
            if livro_destaque is None or (
                quantidade > livro_destaque[1]
                or (
                    quantidade == livro_destaque[1]
                    and livro["titulo"].casefold() < livro_destaque[0]["titulo"].casefold()
                )
            ):
                livro_destaque = candidato

    usuario_destaque = None
    for indice, usuario in enumerate(usuarios):
        quantidade = totais_usuarios[indice]
        if quantidade > 0:
            candidato = (usuario, quantidade)
            if usuario_destaque is None or (
                quantidade > usuario_destaque[1]
                or (
                    quantidade == usuario_destaque[1]
                    and usuario["nome"].casefold() < usuario_destaque[0]["nome"].casefold()
                )
            ):
                usuario_destaque = candidato

    categorias = {}
    for livro in livros:
        chave = livro["categoria"].casefold()
        if chave not in categorias:
            categorias[chave] = {"nome": livro["categoria"], "quantidade": 0}
        categorias[chave]["quantidade"] += 1

    categoria_destaque = None
    for dados in categorias.values():
        if categoria_destaque is None or (
            dados["quantidade"] > categoria_destaque["quantidade"]
            or (
                dados["quantidade"] == categoria_destaque["quantidade"]
                and dados["nome"].casefold() < categoria_destaque["nome"].casefold()
            )
        ):
            categoria_destaque = dados

    total_exemplares = 0
    disponiveis = 0
    for livro in livros:
        total_exemplares += livro["total"]
        disponiveis += livro["disponiveis"]
    percentual_utilizacao = 0
    if total_exemplares > 0:
        percentual_utilizacao = (total_exemplares - disponiveis) / total_exemplares * 100

    print("\n--- RELATÓRIO CONSOLIDADO ---")
    print(f"Livros cadastrados: {len(livros)}")
    print(f"Usuários cadastrados: {len(usuarios)}")
    print(f"Empréstimos realizados: {total_realizados}")
    print(f"Empréstimos ativos: {total_ativos}")
    print(f"Devoluções realizadas: {total_devolvidos}")

    if livro_destaque is None:
        print("Livro mais emprestado entre os atuais: nenhum dado disponível.")
    else:
        print(
            f"Livro mais emprestado entre os atuais: {livro_destaque[0]['titulo']} "
            f"({livro_destaque[1]} empréstimos)"
        )
    if usuario_destaque is None:
        print("Usuário atual que mais utilizou a biblioteca: nenhum dado disponível.")
    else:
        print(
            f"Usuário atual que mais utilizou: {usuario_destaque[0]['nome']} "
            f"({usuario_destaque[1]} empréstimos)"
        )

    if categoria_destaque is None:
        print("Categoria com maior quantidade de livros: nenhum dado disponível.")
        print("Quantidade de livros por categoria: sem livros cadastrados.")
    else:
        print(
            f"Categoria com maior quantidade: {categoria_destaque['nome']} "
            f"({categoria_destaque['quantidade']} livro(s))"
        )
        print("Quantidade de livros por categoria:")
        categorias_ordenadas = sorted(
            categorias.values(), key=lambda dados: dados["nome"].casefold()
        )
        for dados in categorias_ordenadas:
            print(f"- {dados['nome']}: {dados['quantidade']}")

    print(f"Percentual de utilização do acervo: {percentual_utilizacao:.2f}%")


def main():
    """Mantém o menu ativo até que a pessoa escolha encerrar o programa."""
    while True:
        exibir_menu()
        opcao = ler_inteiro("Informe a opção desejada: ")

        match opcao:
            case 1:
                cadastrar_livro()
            case 2:
                cadastrar_usuario()
            case 3:
                listar_livros()
            case 4:
                listar_usuarios()
            case 5:
                realizar_emprestimo()
            case 6:
                realizar_devolucao()
            case 7:
                consultar_livro()
            case 8:
                resumo_biblioteca()
            case 9:
                alterar_livro()
            case 10:
                alterar_usuario()
            case 11:
                excluir_livro()
            case 12:
                excluir_usuario()
            case 13:
                exibir_matriz_movimentacao()
            case 14:
                consultar_analise_estatistica()
            case 15:
                gerar_ranking_livros()
            case 16:
                realizar_busca_recursiva()
            case 17:
                consultar_soma_recursiva()
            case 18:
                gerar_relatorio_consolidado()
            case 0:
                print("Aplicação encerrada.")
                break
            case _:
                print("Opção inválida. Escolha uma opção do menu.")


if __name__ == "__main__":
    main()
