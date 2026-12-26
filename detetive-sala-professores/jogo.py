"""Detetive: o caso da sala dos professores (tudo fictício).

Caso final da série Detetive DS: o aluno examina as 20 evidências,
responde às cinco perguntas da investigação e recebe a pontuação.
Integra lógica, logs de rede, SQL, Python e mensagens (IA).
Conceitos: dicionário, menu com while, função, pontuação.
"""

EVIDENCIAS = {
    "1": "Vítima: professor fictício A, encontrado na sala dos professores.",
    "2": "Ele entrou na sala às 17:50.",
    "3": "Às 17:55 chegou uma mensagem sobre uma prova vazada.",
    "4": "Câmera do corredor registrou movimento às 18:00.",
    "5": "O crachá de B abriu a sala às 18:10.",
    "6": "C estava na biblioteca às 18:10, confirmado.",
    "7": "D passou pelo corredor às 18:15.",
    "8": "O computador de B acessou a rede às 18:12.",
    "9": "O arquivo da prova foi alterado às 18:13.",
    "10": "Havia uma xícara de café sobre a mesa.",
    "11": "A janela estava fechada por dentro.",
    "12": "A porta não tinha sinal de arrombamento.",
    "13": "B tinha a chave reserva da sala.",
    "14": "O álibi de C foi confirmado pela bibliotecária.",
    "15": "D ouviu uma discussão por volta das 18:14.",
    "16": "O relógio da sala parou às 18:14.",
    "17": "Uma mensagem apagada foi recuperada do celular da vítima.",
    "18": "Impressão digital fictícia na maçaneta, de quem tinha a chave reserva.",
    "19": "Motivo provável: impedir a descoberta do vazamento da prova.",
    "20": "A conclusão exige cruzar crachá, câmera, IP, arquivo e álibis.",
}

PERGUNTAS = [
    ("Quem é a vítima? (A, B, C ou D)", "a"),
    ("Que horas o crime aconteceu? (formato 18:14)", "18:14"),
    ("Qual foi o motivo? Digite: vazamento da prova", "vazamento da prova"),
    ("Quem tinha álibi confirmado? (A, B, C ou D)", "c"),
    ("Quem é o responsável? (A, B, C ou D)", "b"),
]


def investigar():
    vistas = set()
    while True:
        print(f"\nEvidências examinadas: {len(vistas)}/20")
        print("Digite o número da evidência (1 a 20) ou 0 para responder às perguntas.")
        escolha = input("Evidência: ").strip()
        if escolha == "0":
            return vistas
        if escolha in EVIDENCIAS:
            print(">", EVIDENCIAS[escolha])
            vistas.add(escolha)
        else:
            print("Número inválido.")


def responder(vistas):
    pontos = 0
    print("\n--- Relatório final da investigação ---")
    for pergunta, gabarito in PERGUNTAS:
        resposta = input(pergunta + " ").strip().lower()
        if resposta == gabarito:
            pontos += 1
            print("  Correto.")
        else:
            print("  Não confere com as evidências.")
    print(f"\nPontuação: {pontos}/5 nas perguntas, {len(vistas)}/20 evidências examinadas.")
    if pontos == 5:
        print("Caso resolvido com prova, não com chute. É assim que DS trabalha.")


def main():
    print("Um professor fictício foi encontrado sem vida na sala dos professores.")
    print("Descubra quem é a vítima, o horário, o motivo, os suspeitos e o responsável.")
    vistas = investigar()
    responder(vistas)


if __name__ == "__main__":
    main()
