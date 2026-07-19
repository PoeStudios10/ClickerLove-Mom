from kivy.app import App
from kivy.uix.button import Button
import random

class MiApp(App):
    def build(self):
        # Diseñamos el botón con un fondo rosa/amoroso
        self.boton = Button(
            text="¡Presiona aquí, Mamá! ❤️",
            font_size='20sp',
            background_color=(0.95, 0.25, 0.45, 1)
        )
        self.boton.bind(on_press=self.generar_mensaje)
        return self.boton

    def generar_mensaje(self, instance):
        # Una lista gigante con muchísimo amor para ella
        frases = [
            "¡Eres la mejor mamá del mundo entero! ❤️",
            "Gracias por tu amor incondicional todos los días. ✨",
            "Tu sonrisa hace que todo sea muchísimo mejor. 🌸",
            "¡Te quiero muchísimo, mamá! Eres mi ejemplo. 🥰",
            "Gracias por apoyarme siempre y estar ahí para mí. 🌟",
            "Hoy es un día perfecto para recordarte lo especial que eres. 💝",
            "El mundo es más bonito simplemente porque tú estás en él. 🌍",
            "¡Tu comida es el mejor abrazo del mundo! 🍲✨",
            "Gracias por guiarme, cuidarme y darme los mejores consejos. 👑",
            "No hay palabras suficientes para agradecerte todo lo que haces. 🌹",
            "Eres el pilar más fuerte y hermoso de mi vida. 💪❤️",
            "¡Cada día que pasa te admiro muchísimo más! ⭐",
            "Gracias por enseñarme a ser fuerte y a nunca rendirme. 💖",
            "Tus abrazos son el lugar más seguro y cálido del planeta. 🏡✨",
            "¡Que la vida te devuelva toda la felicidad que nos das! 🎉",
            "Eres pura luz, paciencia y amor. ¡Te amo, mamá! ☀️",
            "Tu amor es el motor que me impulsa a ser mejor cada día. 🚀",
            "Gracias por escucharme siempre, incluso cuando no sé qué decir. 🗣️💞",
            "La palabra 'mamá' significa todo lo bueno de este mundo. 🗺️",
            "¡No hay tesoro más grande en la tierra que tenerte a mi lado! 💎",
            "Eres mi refugio seguro en cualquier tormenta. ☔🏡",
            "Gracias por celebrar mis alegrías y levantarme en las caídas. 🏅",
            "¡Tu corazón es un lugar infinito lleno de bondad y ternura! 🤍"
        ]
        self.boton.text = random.choice(frases)

if __name__ == '__main__':
    MiApp().run()
