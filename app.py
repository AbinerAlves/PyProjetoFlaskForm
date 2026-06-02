from flask import Flask, render_template, request
#Cria a aplicações Flask
app = Flask(__name__)

@app.route('/')
def exibir_formulario():
    return render_template('formulario.html', resultado='Aguardandp p envio...!')

@app.route('/processar', methods=['POST'])
def resultado():

    """
    Esta fução recebe os dados enviados pelo formulario,
     processa com estruturas condicionais e retorna uma mensagem
      personalizada
    :return:
    """

    #capturar os dados do formulário
    #request.form é um dicionário com todos os campos enviados
    #O nome entre colchetes deve ser igual ao nome 'name' do campo do  formulário HTML

nome = request.form.get['nome'] #Captura o campo nome
idade = request.form.get['idade'] #Captura o campo idade
curso = request.form.get['curso'] #Captura o campo curso

#Validação de dados
    if not nome or not idade or not curso:
        mensagem_reusltado = "ERRO: Tdos os campos são obrigatórios"
    else:
        idade = int(idade)
        mensagem_base = f"Olá {nome}, Você tem {idade} anos e está no curso de {curso}!"
    if idade_int < 18:
        mensagem_reusltado = "Você é menor de idade"
        elif idade_int >= 18  and idade_int < 60:
            mensagem_idade= "Você é adulto"
        else:
            mensagem_idade = "Você é experiente!"

        #Estrutura condicional para o curso
        if curso == "Python":
            mensagem_curso = "Ótima escolha, você é versátil!"
        elif curso == "Flask":
            mensagem_curso = "Excelente escolha gafanhoto!"
        elif curso == "HTML/CSS"
            mensagem_curso= "Fundamental pequenino gafanhoto!"
        else:
            mensagem_curso = "curso interessante"
        mensagem_reusltado = f"{mensagem_base}\n {mensagem_idade}\n {mensagem_curso}"

        mensagem_reusltado = "Sucesso!"\n mensagem_reusltado

return render_template('resultado.html', resultado=mensagem_reusltado)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0' port=5000)
