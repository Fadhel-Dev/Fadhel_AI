import flet as ft

def main(page: ft.Page):
    page.title = "Fadhel AI"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    # واجهة التطبيق
    txt_field = ft.TextField(label="اسأل Fadhel AI...", width=300)
    result_text = ft.Text(value="مرحباً، أنا Fadhel AI، كيف أساعدك اليوم؟", size=18)

    def button_clicked(e):
        result_text.value = f"لقد كتبت: {txt_field.value}"
        page.update()

    page.add(
        ft.Column(
            [
                ft.Text("Fadhel AI", size=30, weight="bold", color="blue"),
                result_text,
                txt_field,
                ft.ElevatedButton("إرسال", on_click=button_clicked),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

ft.app(target=main)
