#import flet as ft
from datetime import datetime


#def main(page: ft.Page):
   # greeting_text = ft.Text("Hello world")
   # page.title = "Мое первое приложение"

   # name_input = ft.TextField(label='Введите имя')

   # greeting_history = []
   # history_text = ft.Text('История приветствии')

    #def on_button_click(_):
     #   name = name_input.value.strip()
       # print(name)

        # print(greeting_text.value)
      #  timestamp = datetime.now().strftime('%H:%M')
       # if name:
      #    greeting_text.value = f"{timestamp}Hello {name}"
      #    name_input.value = ''

          #greeting_history.append(timestamp + '-' + name)
       #   greeting_history.append(f"{timestamp} - {name}")
       #   history_text.value = f"история приветствий: \n" + "\n".join(greeting_history)
      #  else:
    
       #     greeting_text.value = "Введите корректное имя"
       #     greeting_text.color = ft.Colors.RED

        # print(greeting_text.value)

     #   page.update()

   # name_input = ft.TextField(label=" Введите имя", on_submit=on_button_click)
   # name_button = ft.ElevatedButton('send', icon=ft.Icons.SEND, on_click=on_button_click)



    #name_button_text = ft.TextButton('send')
    #name_button_icon = ft.IconButton(icon=ft.Icons.SEND)



  #  page.add(greeting_text, name_input, name_button)


#ft.app(target=main, view=ft.WEB_BROWSER)




def greetings():
    name = input("введите ваще имя")
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 6:
        print(f"доброй ночи, {name}")
    elif hour >= 6 and hour < 12:
        print(f"доброе утроб {name}")
    elif hour >= 12 and hour < 18:
        print(f"добрый вечер, {name}")
    elif hour >= 18 and hour < 24:
        print(f"доброй ночи, {name}")

while True:
    age = input("введите ваш возраст:")
    if not age:
        print("ошибка: введите возраст")
        continue
    try:
        age = int(age)
        break
    print (f"привет {name}! тебе {age} лет!")




