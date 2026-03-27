
import calendar
import datetime 

import flet as ft


def main(page: ft.Page):
    texto_valor = ft.Text()
    

    #Funciones
    def on_checkbox_change(e: ft.ControlEvent):
        if e.control.value == True:
            txt_numero.read_only = False
        else:
            txt_numero.read_only = True
            txt_numero.value = ""

        texto_valor.value = e.control.value
        page.update()



    def on_fecha_change(e: ft.Event[ft.DatePicker]):
        page.add(ft.Text(f"Fecha de inicio seleccionada: {e.control.value}"))
       

    
    #Variables 
    checkbox = ft.Checkbox(label="Activar", value=False, on_change=on_checkbox_change)
    txt_numero = ft.TextField(label="Número", value="", read_only = True)

    btn_fechaInicio = ft.Button(content="Seleccionar fecha de inicio")
    today = datetime.datetime.now()
   
    page.locale = ft.Locale("es", "ES") 
    d = ft.DatePicker(
        locale=page.locale,
        first_date=datetime.datetime(year=today.year - 1, month=1, day=1),
        last_date=datetime.datetime(year=today.year + 1, month=today.month, day=20),
        on_change=on_fecha_change
        #on_dismiss=handle_dismissal,
    )
    fechaFin = ft.DatePicker(value=datetime.datetime.now())#TODO: Crea un DatePicker para seleccionar la fecha de fin. Asegúrate de que la fecha de fin no pueda ser anterior a la fecha de inicio.


    contenedor_principal = ft.Container(
        bgcolor="#f4f5b5",
        padding=20,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    
                    controls=[
                        checkbox,
                        texto_valor,
                        txt_numero,
                        ft.Button(
                                    content="Fecha inicio",
                                    icon=ft.Icons.CALENDAR_MONTH,
                                    on_click=lambda e: page.show_dialog(d),
                                ),
                        ft.Button(
                                    content="Fecha fin",
                                    icon=ft.Icons.CALENDAR_MONTH,
                                    on_click=lambda e: page.show_dialog(d),
                                )
                                     
                    ],
                    #horizontal_alignment=ft.CrossAxisAlignment.CENTER
                ),
                
            ],
           
        )
    )


    #Añadir a la página
    page.add(contenedor_principal)


ft.run(main)
