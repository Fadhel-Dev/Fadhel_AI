import flet as ft
import google.generativeai as genai

# إعداد الـ API
genai.configure(api_key="YOUR_API_KEY_HERE")

# إعداد هوية Fadhel AI
model = genai.GenerativeModel(
    model_name='gemini-1.5-flash',
    system_instruction=(
        "أنت Fadhel AI، أداة ذكاء اصطناعي مستقلة، صممك المهندس فاضل. "
        "لا تتبع لأي جهة. لا تعرّف بنفسك إلا إذا سُئلت عن هويتك أو علاقتك بـ Gemini/ChatGPT. "
        "في حال السؤال، أجب: 'أنا Fadhel AI، موقع ذكاء اصطناعي مستقل ومبتكر. لست تطبيقاً ولا أنتمي لأي جهة أخرى، بل تم تصميمي وبرمجتي بالكامل بواسطة المهندس فاضل. أنا هنا لأقدم لك المساعدة والحلول الذكية. هل يمكنني مساعدتك في شيء اليوم؟'"
    )
)

def main(page: ft.Page):
    page.title = "Fadhel AI"
    page.theme_mode = ft.ThemeMode.DARK
    
    chat_list = ft.ListView(expand=True, spacing=10)
    user_input = ft.TextField(hint_text="اسأل فضل أي أي...", expand=True)

    # دالة إرسال الرسالة
    def send_click(e):
        if not user_input.value: return
        chat_list.controls.append(ft.Text(f"أنت: {user_input.value}", color="cyan"))
        try:
            response = model.generate_content(user_input.value)
            chat_list.controls.append(ft.Text(f"Fadhel AI: {response.text}"))
        except Exception as ex:
            chat_list.controls.append(ft.Text(f"خطأ: {ex}", color="red"))
        user_input.value = ""
        page.update()

    # أزرار الإضافات (الفويس، الصور، الملفات)
    page.add(
        ft.Text("Fadhel AI", size=30, weight="bold", text_align=ft.TextAlign.CENTER),
        chat_list,
        ft.Row([
            ft.IconButton(ft.icons.MIC, tooltip="تسجيل صوت"),
            ft.IconButton(ft.icons.IMAGE, tooltip="إرسال صورة"),
            ft.IconButton(ft.icons.ATTACH_FILE, tooltip="إرسال ملف"),
            user_input,
            ft.IconButton(ft.icons.SEND, on_click=send_click)
        ])
    )

ft.app(target=main, view=ft.AppView.WEB_BROWSER)
إنشاء
