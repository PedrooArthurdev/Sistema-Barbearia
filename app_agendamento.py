import streamlit as st
import json
import os
from datetime import date

st.set_page_config(page_title="Barbearia do Pedro", page_icon="")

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
        dia_atual = self.obter_dia(data)
        
        if dia_atual[horario] is not None:
            return False, f"Erro: O horário {horario} já está ocupado por {dia_atual[horario]}!"

        dia_atual[horario] = cliente
        self.salvar_dados()
        return True, f"Sucesso! {cliente} agendado para {data} às {horario}."

    def cancelar(self, data, horario):
        if data not in self.agenda:
            return False, "Erro: Nenhum agendamento nessa data."
            
        dia_atual = self.agenda[data]
        if dia_atual[horario] is None:
            return False, "Erro: Já está livre!"
        
        dia_atual[horario] = None
        self.salvar_dados()
        return True, f"Horário {horario} liberado com sucesso."

st.title("💈 Barbearia do Pedro")
st.subheader("Sistema de Gerenciamento de Horários")

sistema = SistemaAgenda()

data_selecionada = st.sidebar.date_input(" Escolha a Data", date.today())
data_str = data_selecionada.strftime("%d/%m")

st.write(f"###  Agenda para: {data_str}")

col1, col2 = st.columns([1, 2])

with col1:
    st.info(" **Novo Agendamento**")
    
    nome_cliente = st.text_input("Nome do Cliente:")
    horario_escolhido = st.selectbox("Escolha o Horário:", HORARIOS_DISPONIVEIS)
    
    if st.button("Agendar Horário"):
        if not nome_cliente:
            st.warning("Digite o nome do cliente!")
        else:
            sucesso, mensagem = sistema.agendar(data_str, horario_escolhido, nome_cliente)
            if sucesso:
                st.success(mensagem)
            else:
                st.error(mensagem)

    st.write("---")
    if st.button("Cancelar Selecionado"):
         sucesso, mensagem = sistema.cancelar(data_str, horario_escolhido)
         if sucesso:
             st.success(mensagem)
         else:
             st.error(mensagem)

with col2:
    st.write(" **Disponibilidade do Dia**")
    
    dia_dados = sistema.obter_dia(data_str)
    
    for hora in HORARIOS_DISPONIVEIS:
        cliente = dia_dados[hora]
        
        if cliente is None:
            st.success(f" {hora} - LIVRE")
        else:
            st.error(f" {hora} - {cliente}")

st.write("---")
st.caption("Sistema desenvolvido com Python e Streamlit ")