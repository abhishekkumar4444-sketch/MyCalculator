
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class CalculatorApp(App):

    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        root.add_widget(Label(
            text="MY CALCULATOR",
            font_size=28
        ))

        self.num1 = TextInput(
            hint_text="First Number",
            multiline=False,
            input_filter="float"
        )

        self.num2 = TextInput(
            hint_text="Second Number",
            multiline=False,
            input_filter="float"
        )

        root.add_widget(self.num1)
        root.add_widget(self.num2)

        self.result = Label(
            text="Result: 0",
            font_size=25
        )

        root.add_widget(self.result)

        operations = BoxLayout(
            spacing=10
        )

        for symbol in ["+", "-", "*", "/"]:
            btn = Button(text=symbol)
            btn.bind(
                on_press=lambda instance, op=symbol:
                self.calculate(op)
            )
            operations.add_widget(btn)

        root.add_widget(operations)

        return root

    def calculate(self, op):
        try:
            a = float(self.num1.text)
            b = float(self.num2.text)

            if op == "+":
                answer = a + b
            elif op == "-":
                answer = a - b
            elif op == "*":
                answer = a * b
            elif op == "/":
                if b == 0:
                    self.result.text = "Cannot divide by zero"
                    return
                answer = a / b

            self.result.text = "Result: " + str(answer)

        except ValueError:
            self.result.text = "Enter valid numbers"


CalculatorApp().run()
          
