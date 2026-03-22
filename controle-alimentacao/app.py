from flask import Flask, render_template, request, redirect, url_for, jsonify
from datetime import date
import database
import calculos

app = Flask(__name__)

# Inicializar banco de dados
database.init_db()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/presenca', methods=['GET', 'POST'])
def registrar_presenca():
    if request.method == 'POST':
        data_atual = date.today().isoformat()
        turma_id = request.form['turma_id']
        presentes = int(request.form['presentes'])
        total_alunos = int(request.form['total_alunos'])
        ausentes = total_alunos - presentes

        database.registrar_presenca(data_atual, turma_id, presentes, ausentes)
        return redirect(url_for('presenca_sucesso'))

    turmas = database.get_turmas()
    return render_template('presenca.html', turmas=turmas)


@app.route('/presenca/sucesso')
def presenca_sucesso():
    return render_template('sucesso.html', mensagem="Presença registrada com sucesso!")


@app.route('/calcular')
def calcular_comida():
    data_atual = date.today().isoformat()
    presencas = database.get_presenca_dia(data_atual)

    if not presencas:
        return render_template('erro.html', mensagem="Ainda não há registros de presença para hoje.")

    total_alunos = calculos.calcular_total_alunos_presentes(presencas)
    alimentos = database.get_alimentos()
    quantidades = calculos.calcular_quantidades_comida(total_alunos, alimentos)
    relatorio = calculos.gerar_relatorio_producao(total_alunos, quantidades)

    return render_template('resultado.html',
                           total_alunos=total_alunos,
                           quantidades=quantidades,
                           relatorio=relatorio)


@app.route('/rodizio')
def rodizio():
    turmas = database.get_turmas()

    # Separa turmas por turno
    turmas_manha = [t for t in turmas if t[3] == 'Manhã']
    turmas_tarde = [t for t in turmas if t[3] == 'Tarde']

    # Versão simples sem rodízio (só lista as turmas)
    return render_template('rodizio_simples.html',
                           turmas_manha=turmas_manha,
                           turmas_tarde=turmas_tarde)


@app.route('/api/resumo')
def api_resumo():
    """Endpoint para retornar dados em JSON (para futuras integrações)"""
    data_atual = date.today().isoformat()
    presencas = database.get_presenca_dia(data_atual)
    total_alunos = calculos.calcular_total_alunos_presentes(presencas) if presencas else 0

    return jsonify({
        'data': data_atual,
        'total_alunos': total_alunos,
        'presencas_registradas': len(presencas) > 0
    })


if __name__ == '__main__':
    app.run(debug=True)