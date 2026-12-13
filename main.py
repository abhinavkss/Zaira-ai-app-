from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class ZairaApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text='ZAIRA AI', font_size=32, bold=True))
        layout.add_widget(Label(text='Hi Abhinav! Njan ZAIRA aanu', font_size=18))
        self.input = TextInput(hint_text='Enthengilum chodikk...', size_hint_y=None, height=50)
        layout.add_widget(self.input)
        btn = Button(text='Ask ZAIRA', size_hint_y=None, height=50)
        btn.bind(on_press=self.reply)
        layout.add_widget(btn)
        self.out = Label(text='', font_size=18)
        layout.add_widget(self.out)
        return layout
    def reply(self, x):
        q = self.input.text.lower()
        if 'hi' in q or 'hello' in q:
            self.out.text = 'Hi! Entha vishesham?'
        elif 'peru' in q or 'name' in q:
            self.out.text = 'Ente peru ZAIRA!'
        elif 'sneh' in q or 'love' in q:
            self.out.text = 'Aww, njanum!'
        else:
            self.out.text = 'Njan kettuu! ' + self.input.text

ZairaApp().run()
