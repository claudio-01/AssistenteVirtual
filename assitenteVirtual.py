
import datetime
import random
import torch
tokenizer = torch.hub.load('huggingface/pytorch-transformers', 'tokenizer', 'bert-base-cased')

# Função simples de processamento de linguagem natural baseada em palavras-chave
def processar_mensagem(mensagem):
    mensagem = mensagem.lower()  # Converter para minúsculas para facilitar a comparação
    
    # Dicionário de intenções e respostas
    intencoes = {
        "saudacao": ["oi", "ola", "bom dia", "boa tarde", "boa noite"],
        "despedida": ["tchau", "adeus", "até logo"],
        "hora": ["hora", "que horas são", "horario"],
        "nome": ["nome", "quem é você", "quem voce e"],
        "ajuda": ["ajuda", "o que você faz", "o que voce faz"]
    }
    
    # Respostas correspondentes
    respostas = {
        "saudacao": ["Olá! Como posso ajudar?", "Oi! Tudo bem?", "Bom dia! O que deseja?"],
        "despedida": ["Tchau! Volte sempre.", "Adeus! Até a próxima.", "Até logo!"],
        "hora": [f"A hora atual é {datetime.datetime.now().strftime('%H:%M:%S')}."],
        "nome": ["Eu sou um assistente virtual simples criado com Python."],
        "ajuda": ["Eu posso responder saudações, despedidas, dizer a hora, meu nome e oferecer ajuda básica."]
    }
    
    # Verificar intenções
    for intencao, palavras in intencoes.items():
        if any(palavra in mensagem for palavra in palavras):
            return random.choice(respostas[intencao])
    
    # Resposta padrão se não reconhecer
    return "Desculpe, não entendi. Pode repetir?"

# Função principal do assistente virtual
def assistente_virtual():
    print("Assistente Virtual: Olá! Digite sua mensagem ou 'sair' para encerrar.")
    
    while True:
        mensagem = input("Você: ")
        if mensagem.lower() == "sair":
            print("Assistente Virtual: Tchau! Até logo.")
            break
        resposta = processar_mensagem(mensagem)
        print(f"Assistente Virtual: {resposta}")

# Executar o assistente
if __name__ == "__main__":
    assistente_virtual()