import flet as ft

def main(page: ft.Page):
    page.title = 'Calculadora TMB'
    page.horizontal_alignment = ft.MainAxisAlignment.CENTER
    page.vertical_alignment = ft.VerticalAlignment.CENTER
    page.window.height = 700
    page.window.width = 500
    page.window.maximizable = False
    page.window.resizable = False
    page.appbar = ft.AppBar(
        leading=ft.Icon(ft.Icons.CALCULATE),
        leading_width=40,
        title=ft.Text("CALCULADORA TMB", weight=ft.FontWeight.BOLD),
        center_title=False,
    )
    page.theme = ft.Theme(
        color_scheme=ft.ColorScheme(
            primary=ft.Colors.GREEN,
        )
    )

    #------------------------ CHECKBOX GÊNERO -----------------------------

    escolha_genero_masculino = ft.Checkbox(label='Masculino')
    escolha_genero_feminino = ft.Checkbox(label='Feminino')

    def atualizar_check(e):
        if e.control == escolha_genero_masculino and escolha_genero_masculino.value:
            escolha_genero_feminino.value = False
        elif e.control == escolha_genero_feminino and escolha_genero_feminino.value:
            escolha_genero_masculino.value = False
        page.update()

    escolha_genero_masculino.on_change = atualizar_check
    escolha_genero_feminino.on_change = atualizar_check

    radio_group_escolha_genero = ft.Row(
        controls=[escolha_genero_masculino, escolha_genero_feminino],
        alignment=ft.MainAxisAlignment.CENTER
    )

    #----------------------- TEXT FIELDS -------------------------------

    text_field_idade = ft.TextField(
        label='Digite sua idade',
        suffix_text='anos',
        icon=ft.Icons.CALENDAR_MONTH
    )

    text_field_peso = ft.TextField(
        label='Digite seu peso',
        suffix_text='kg',
        icon=ft.Icons.BALANCE
    )

    text_field_altura = ft.TextField(
        label='Digite sua altura',
        suffix_text='cm',
        icon=ft.Icons.HEIGHT
    )

    coluna_text_fields = ft.Column(
        controls=[
            ft.Row(controls=[ft.Text('Idade:  '), text_field_idade], spacing=20),
            ft.Row(controls=[ft.Text('Peso:   '), text_field_peso], spacing=20),
            ft.Row(controls=[ft.Text('Altura: '), text_field_altura], spacing=20),
        ]
    )

    #----------------------- RESULTADO ----------------------------

    texto_resultado = ft.Text('', size=18, weight=ft.FontWeight.BOLD)

    #---------------------- BOTÃO CALCULAR ------------------------------

    def mostrar_snackbar(mensagem: str, cor: str = ft.Colors.RED_400):
        snackbar = ft.SnackBar(
            content=ft.Text(mensagem, color=ft.Colors.WHITE),
            bgcolor=cor,
            duration=3000,
            behavior=ft.SnackBarBehavior.FLOATING,
        )

        page.overlay.append(snackbar)
        snackbar.open = True
        page.update()


    def calcular_tmb(e):
        try:
            idade = int(text_field_idade.value)
            peso = float(text_field_peso.value)
            altura = float(text_field_altura.value)
        except Exception:
            mostrar_snackbar("Preencha idade, peso e altura com números válidos.")
            return

        if not (escolha_genero_masculino.value or escolha_genero_feminino.value):
            mostrar_snackbar("Selecione o gênero (Masculino ou Feminino).")
            return

        if escolha_genero_masculino.value:
            tmb = 88.362 + (13.397 * peso) + (4.799 * altura) - (5.677 * idade)
        else:
            tmb = 447.593 + (9.247 * peso) + (3.098 * altura) - (4.330 * idade)

        texto_resultado.value = f"(🔥) Sua Taxa Metabólica Basal é: {tmb:.2f} kcal/dia"
        page.update()

    botao_calcular_tmb = ft.FilledButton(
        text='CALCULAR',
        icon=ft.Icons.CALCULATE,
        height=50,
        width=200,
        on_click=calcular_tmb
    )

    # --- Centralizando o botão ---
    botao_centralizado = ft.Row(
        controls=[botao_calcular_tmb],
        alignment=ft.MainAxisAlignment.CENTER
    )

    #---------------------------- CARD (Resultado) ------------------------------------
    card_informacoes = ft.Card(
        content=ft.Column(
            controls=[
                texto_resultado,
                ft.Text('Este é seu gasto calórico em repouso.')
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10
        ),
        height=220,
        width=500,
        elevation=20,
        shadow_color=ft.Colors.GREEN_300
    )

    #----------------------------- COLUNA PRINCIPAL -------------------------------

    coluna_principal = ft.Column(
        controls=[
            ft.Row(controls=[ft.Text('Gênero: '), radio_group_escolha_genero]),
            ft.Divider(),
            coluna_text_fields,
            ft.Divider(),
            botao_centralizado,
            ft.Divider(),
            card_informacoes
        ],
        alignment=ft.VerticalAlignment.CENTER
    )

    page.add(ft.Stack(controls=[coluna_principal]))

ft.app(main)
