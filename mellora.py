from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.metrics import dp


Window.size = (390, 844)


# ==========================================================
# LOGIN
# ==========================================================

class LoginScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(30),
            spacing=dp(12)
        )

        layout.add_widget(
            Label(
                text="MELLORA",
                font_size=dp(28),
                size_hint_y=None,
                height=dp(60)
            )
        )

        layout.add_widget(
            Label(
                text="D R I N K S",
                font_size=dp(11),
                size_hint_y=None,
                height=dp(30)
            )
        )

        layout.add_widget(
            Label(
                text="Welcome Back!",
                font_size=dp(20),
                size_hint_y=None,
                height=dp(45)
            )
        )

        layout.add_widget(
            Label(
                text="Login to continue",
                font_size=dp(11),
                size_hint_y=None,
                height=dp(30)
            )
        )

        self.email = TextInput(
            hint_text="Email or Phone",
            multiline=False,
            size_hint_y=None,
            height=dp(48)
        )

        self.password = TextInput(
            hint_text="Password",
            password=True,
            multiline=False,
            size_hint_y=None,
            height=dp(48)
        )

        layout.add_widget(self.email)
        layout.add_widget(self.password)

        login_button = Button(
            text="Login",
            size_hint_y=None,
            height=dp(52)
        )

        login_button.bind(
            on_release=self.login
        )

        layout.add_widget(login_button)

        layout.add_widget(Label())

        self.add_widget(layout)

    def login(self, instance):

        if self.email.text.strip() and self.password.text.strip():
            self.manager.current = "home"


# ==========================================================
# FUNGSI NAVIGATION
# ==========================================================

def create_navigation(screen):

    navigation = BoxLayout(
        orientation="horizontal",
        size_hint_y=None,
        height=dp(60)
    )

    home_button = Button(
        text="Beranda"
    )

    menu_button = Button(
        text="Menu"
    )

    cart_button = Button(
        text="Keranjang"
    )

    account_button = Button(
        text="Akun"
    )

    def go_home(instance):
        screen.manager.current = "home"

    def go_menu(instance):
        screen.manager.current = "menu"

    def go_cart(instance):
        screen.manager.current = "cart"

    def go_account(instance):
        screen.manager.current = "account"

    home_button.bind(
        on_release=go_home
    )

    menu_button.bind(
        on_release=go_menu
    )

    cart_button.bind(
        on_release=go_cart
    )

    account_button.bind(
        on_release=go_account
    )

    navigation.add_widget(home_button)
    navigation.add_widget(menu_button)
    navigation.add_widget(cart_button)
    navigation.add_widget(account_button)

    return navigation


# ==========================================================
# BERANDA
# ==========================================================

class HomeScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(10)
        )

        layout.add_widget(
            Label(
                text="MELLORA",
                font_size=dp(22),
                size_hint_y=None,
                height=dp(50)
            )
        )

        layout.add_widget(
            Label(
                text="Beranda",
                font_size=dp(18),
                size_hint_y=None,
                height=dp(40)
            )
        )

        layout.add_widget(
            Label(
                text="Halaman Beranda"
            )
        )

        layout.add_widget(Label())

        layout.add_widget(
            create_navigation(self)
        )

        self.add_widget(layout)


# ==========================================================
# MENU
# ==========================================================

class MenuScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(10)
        )

        layout.add_widget(
            Label(
                text="MELLORA",
                font_size=dp(22),
                size_hint_y=None,
                height=dp(50)
            )
        )

        layout.add_widget(
            Label(
                text="Menu",
                font_size=dp(18),
                size_hint_y=None,
                height=dp(40)
            )
        )

        layout.add_widget(
            Label(
                text="Halaman Menu"
            )
        )

        layout.add_widget(Label())

        layout.add_widget(
            create_navigation(self)
        )

        self.add_widget(layout)


# ==========================================================
# KERANJANG
# ==========================================================

class CartScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(10)
        )

        layout.add_widget(
            Label(
                text="MELLORA",
                font_size=dp(22),
                size_hint_y=None,
                height=dp(50)
            )
        )

        layout.add_widget(
            Label(
                text="Keranjang",
                font_size=dp(18),
                size_hint_y=None,
                height=dp(40)
            )
        )

        layout.add_widget(
            Label(
                text="Halaman Keranjang"
            )
        )

        layout.add_widget(Label())

        layout.add_widget(
            create_navigation(self)
        )

        self.add_widget(layout)


# ==========================================================
# AKUN
# ==========================================================

class AccountScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(10)
        )

        layout.add_widget(
            Label(
                text="MELLORA",
                font_size=dp(22),
                size_hint_y=None,
                height=dp(50)
            )
        )

        layout.add_widget(
            Label(
                text="Akun Saya",
                font_size=dp(18),
                size_hint_y=None,
                height=dp(40)
            )
        )

        layout.add_widget(
            Label(
                text="Mellora\nmellora@gmail.com",
                font_size=dp(13),
                size_hint_y=None,
                height=dp(60)
            )
        )

        logout_button = Button(
            text="Logout",
            size_hint_y=None,
            height=dp(50)
        )

        logout_button.bind(
            on_release=self.logout
        )

        layout.add_widget(logout_button)

        layout.add_widget(Label())

        layout.add_widget(
            create_navigation(self)
        )

        self.add_widget(layout)

    def logout(self, instance):

        login_screen = self.manager.get_screen("login")

        login_screen.email.text = ""
        login_screen.password.text = ""

        self.manager.current = "login"


# ==========================================================
# SCREEN MANAGER
# ==========================================================

class MelloraScreenManager(ScreenManager):
    pass


# ==========================================================
# APLIKASI
# ==========================================================

class MelloraDrinksApp(App):

    def build(self):

        manager = MelloraScreenManager()

        manager.add_widget(
            LoginScreen(
                name="login"
            )
        )

        manager.add_widget(
            HomeScreen(
                name="home"
            )
        )

        manager.add_widget(
            MenuScreen(
                name="menu"
            )
        )

        manager.add_widget(
            CartScreen(
                name="cart"
            )
        )

        manager.add_widget(
            AccountScreen(
                name="account"
            )
        )

        manager.current = "login"

        return manager


# ==========================================================
# MENJALANKAN PROGRAM
# ==========================================================

if __name__ == "__main__":
    MelloraDrinksApp().run()