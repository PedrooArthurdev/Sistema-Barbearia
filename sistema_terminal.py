import json
import os

ARQUIVO_BANCO = "banco_dados.json"

HORARIOS_DISPONIVEIS = [
    "09:00", "10:00", "11:00", "12:00", 
    "13:00", "14:00", "15:00", "16:00", "17:00", "18:00"
]

class SistemaAgenda:
    def __init__(self):
        self.agenda = {} 
        self.carregar_dados()

    def carregar_dados(self):
        if os.path.exists(ARQUIVO_BANCO):
            try:
                with open(ARQUIVO_BANCO, "r") as arquivo:
                    self.agenda = json.load(arquivo)
            except:
                self.agenda = {}
        else:
            self.agenda = {}

    def salvar_dados(self):
        with open(ARQUIVO_BANCO, "w") as arquivo:
            json.dump(self.agenda, arquivo, indent=4)

    def obter_dia(self, data):
        
        if data not in self.agenda:
            dia_vazio = {hora: None for hora in HORARIOS_DISPONIVEIS}
            self.agenda[data] = dia_vazio
        
        return self.agenda[data]

    def agendar(self, data, horario, cliente):
        if horario not in HORARIOS_DISPONIVEIS:
            return "Erro: Horário inválido!"

        dia_atual = self.obter_dia(data)

        if dia_atual[horario] is not None:
            return f"Erro: O horário {horario} já está ocupado por {dia_atual[horario]}!"

        dia_atual[horario] = cliente
        self.salvar_dados()
        return f"Sucesso! {cliente} agendado dia {data} às {horario}."

    def cancelar(self, data, horario):
        if data not in self.agenda:
            return "Erro: Não há agendamentos para esta data."
        
        dia_atual = self.agenda[data]

        if horario not in dia_atual:
             return "Erro: Horário inválido!"

        if dia_atual[horario] is None:
            return "Erro: Já está livre!"
        
        dia_atual[horario] = None
        self.salvar_dados()
        return f"Cancelado com sucesso: {horario} do dia {data} está livre."

    def listar_horarios(self, data):
        dia_atual = self.obter_dia(data)
        
        texto_grade = f"\n--- GRADE DE HORÁRIOS ({data}) ---\n"
        for horario in HORARIOS_DISPONIVEIS:
            cliente = dia_atual[horario]
            status = f"[LIVRE] " if cliente is None else f"AGENDADO p/ {cliente} "
            texto_grade += f"{horario}: {status}\n"
        
        return texto_grade


meu_sistema = SistemaAgenda()

while True:
    print("\n" + "="*30)
    print("1. Ver horários de uma data")
    print("2. Agendar")
    print("3. Cancelar")
    print("4. Sair")
    print("="*30)

    opcao = input("Escolha: ")

    if opcao == "1":
        d = input("Qual data quer ver? (ex: 15/01): ")
        print(meu_sistema.listar_horarios(d))

    elif opcao == "2":
        d = input("Data (ex: 15/01): ")
        h = input("Horário (ex: 14:00): ")
        c = input("Cliente: ")
        print(meu_sistema.agendar(d, h, c))

    elif opcao == "3":
        d = input("Data (ex: 15/01): ")
        h = input("Horário (ex: 14:00): ")
        print(meu_sistema.cancelar(d, h))

    elif opcao == "4":
        break