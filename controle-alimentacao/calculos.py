def calcular_total_alunos_presentes(presencas):
    """
    presencas: lista de tuplas (nome_turma, presentes, ausentes, total_alunos)
    Retorna o total de alunos presentes no dia
    """
    total = 0
    for registro in presencas:
        total += registro[1]  # índice 1 = presentes
    return total


def calcular_quantidades_comida(total_alunos, alimentos):
    """
    total_alunos: número de alunos presentes
    alimentos: lista de tuplas (nome, quantidade_por_aluno, unidade)
    Retorna dicionário com as quantidades totais
    """
    quantidades = {}
    for alimento in alimentos:
        nome = alimento[0]
        qtd_por_aluno = alimento[1]
        unidade = alimento[2]

        # Cálculo principal
        total = total_alunos * qtd_por_aluno

        # Converter para unidades maiores se necessário
        if unidade == 'gramas' and total >= 1000:
            quantidades[nome] = {
                'total': total / 1000,
                'unidade': 'kg',
                'detalhado': f"{total / 1000:.1f} kg ({total} g)"
            }
        elif unidade == 'ml' and total >= 1000:
            quantidades[nome] = {
                'total': total / 1000,
                'unidade': 'litros',
                'detalhado': f"{total / 1000:.1f} litros ({total} ml)"
            }
        else:
            quantidades[nome] = {
                'total': total,
                'unidade': unidade,
                'detalhado': f"{total} {unidade}"
            }

    return quantidades


def gerar_relatorio_producao(total_alunos, quantidades):
    """
    Gera um texto formatado para a cozinha
    """
    relatorio = f"""
    ========================================
    ORDEM DE PRODUÇÃO DO DIA
    ========================================

    Total de alunos presentes: {total_alunos}

    QUANTIDADES NECESSÁRIAS:
    """

    for alimento, dados in quantidades.items():
        relatorio += f"\n  • {alimento}: {dados['detalhado']}"

    relatorio += "\n\n    *Acréscimo de segurança recomendado: +5%*"
    relatorio += "\n========================================\n"

    return relatorio