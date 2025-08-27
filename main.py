from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, SlideTransition
import random

class TelaBoasVindas(Screen):
    def ir_para_tela_filme(self):
        nome = self.ids.nome_input.text.strip()
        if nome == "":
            self.ids.nome_input.hint_text = "Digite seu nome!"
            return
        self.manager.get_screen("tela_filme").definir_nome(nome)
        self.manager.current = "tela_filme"

class TelaFilme(Screen):
    def definir_nome(self, nome):
        self.nome = nome
        self.ids.label_boasvindas.text = f"Olá, {nome}! Escolha um gênero de filme:"

    def sugerir_filme(self):
        genero = self.ids.spinner_genero.text

        filmes_acao = ["Matrix", "John Wick", "Mad Max: Estrada da Fúria"]
        filmes_comedia = ["As Branquelas", "Todo Mundo em Pânico", "Gente Grande"]
        filmes_animacao = ["Toy Story", "O Rei Leão", "Procurando Nemo"]

        if genero == "Escolha um gênero":
            self.ids.resultado.text = "Por favor, escolha um gênero."
        else:
            if genero == "Ação":
                filme = random.choice(filmes_acao)
            elif genero == "Comédia":
                filme = random.choice(filmes_comedia)
            elif genero == "Animação":
                filme = random.choice(filmes_animacao)
            else:
                filme = "Desconhecido"

            self.ids.resultado.text = f"{self.nome}, sua sugestão de filme de {genero} é: {filme}."

class GerenciadorTelas(ScreenManager):
    pass

class FilmeApp(App):
    def build(self):
        sm = GerenciadorTelas(transition=SlideTransition(duration=0.5))
        sm.add_widget(TelaBoasVindas(name="tela_boasvindas"))
        sm.add_widget(TelaFilme(name="tela_filme"))
        sm.current = "tela_boasvindas"
        return sm

if __name__ == "__main__":
    FilmeApp().run()
