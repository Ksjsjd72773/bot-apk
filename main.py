from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle
from kivy.animation import Animation
from kivy.metrics import dp, sp
import threading
import os

APP_PASSWORD = "skinz2026"
Window.clearcolor = (0.06, 0.06, 0.1, 1)


def make_bg(widget, color):
    """Draw a simple rectangle background - no stencil needed."""
    with widget.canvas.before:
        Color(*color)
        widget._bg_rect = Rectangle(size=widget.size, pos=widget.pos)
    widget.bind(size=lambda i, v: setattr(i._bg_rect, 'size', i.size))
    widget.bind(pos=lambda i, v: setattr(i._bg_rect, 'pos', i.pos))


class VpnPopup(FloatLayout):
    """VPN-style confirmation popup - simple, no stencil."""

    def __init__(self, proxy_host, proxy_port, on_confirm, on_cancel, **kwargs):
        super(VpnPopup, self).__init__(**kwargs)
        self.size = Window.size
        self._on_confirm = on_confirm
        self._on_cancel = on_cancel
        self._popup = None

        # Dark overlay
        self.overlay = Widget(size=self.size, pos=(0, 0))
        with self.overlay.canvas.before:
            Color(0, 0, 0, 0.7)
            self._ov_rect = Rectangle(size=self.size, pos=(0, 0))
        self.overlay.bind(size=lambda i, v: setattr(self._ov_rect, 'size', i.size))
        self.add_widget(self.overlay)

        # Popup dialog
        dialog = BoxLayout(orientation='vertical', size_hint=(None, None),
                           size=(320, 320), padding=20, spacing=12,
                           pos_hint={'center_x': 0.5, 'center_y': 0.5})
        make_bg(dialog, (0.12, 0.12, 0.2, 1))
        self._dialog = dialog

        # VPN icon
        icon_lbl = Label(text="\u2601", font_size=sp(40), color=(0.0, 0.9, 0.5, 1),
                         halign='center', size_hint_y=None, height=50)
        dialog.add_widget(icon_lbl)

        # Title
        dialog.add_widget(Label(text="VPN PROXY", font_size=sp(22), bold=True,
                                color=(0.0, 0.9, 0.5, 1), halign='center',
                                size_hint_y=None, height=35))

        # Separator line
        sep = Widget(size_hint_y=None, height=2)
        make_bg(sep, (0.0, 0.8, 0.4, 0.5))
        dialog.add_widget(sep)

        # Question
        dialog.add_widget(Label(text="Are you sure you want\nto activate VPN Proxy?",
                                font_size=sp(14), color=(0.8, 0.8, 0.9, 1), halign='center',
                                size_hint_y=None, height=45))

        # Proxy info
        dialog.add_widget(Label(text=f"Address: {proxy_host}\nPort: {proxy_port}\nType: SOCKS5\nUser: bot | Pass: bot",
                                font_size=sp(13), color=(0.5, 0.8, 0.6, 1), halign='center',
                                size_hint_y=None, height=70))

        # Buttons row
        btn_row = BoxLayout(orientation='horizontal', size_hint_y=None, height=55, spacing=10)

        # Cancel button
        cancel_btn = Button(text="CANCEL", font_size=sp(15), bold=True,
                            color=(0.7, 0.7, 0.8, 1),
                            background_color=(0.2, 0.2, 0.3, 1),
                            size_hint_y=None, height=50)
        cancel_btn.bind(on_press=self._cancel)
        btn_row.add_widget(cancel_btn)

        # Confirm button
        confirm_btn = Button(text="CONNECT", font_size=sp(15), bold=True,
                             color=(1, 1, 1, 1),
                             background_color=(0.0, 0.7, 0.38, 1),
                             size_hint_y=None, height=50)
        confirm_btn.bind(on_press=self._confirm)
        btn_row.add_widget(confirm_btn)

        dialog.add_widget(btn_row)
        self.add_widget(dialog)

        # Fade in animation
        self.opacity = 0
        anim = Animation(opacity=1, duration=0.2)
        anim.start(self)

    def _confirm(self, instance):
        anim = Animation(opacity=0, duration=0.15)
        anim.bind(on_complete=lambda *a: self._close_and(True))
        anim.start(self)

    def _cancel(self, instance):
        anim = Animation(opacity=0, duration=0.15)
        anim.bind(on_complete=lambda *a: self._close_and(False))
        anim.start(self)

    def _close_and(self, confirmed):
        parent = self.parent
        if parent:
            parent.remove_widget(self)
        if confirmed and self._on_confirm:
            self._on_confirm()
        elif not confirmed and self._on_cancel:
            self._on_cancel()


class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super(LoginScreen, self).__init__(**kwargs)
        self.name = 'login'

        root = BoxLayout(orientation='vertical', padding=20, spacing=10)

        # Top spacer
        root.add_widget(Widget(size_hint_y=0.15))

        # Logo
        logo_anchor = AnchorLayout(anchor_x='center', anchor_y='center', size_hint_y=None, height=190)
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logo.jpg')
        if os.path.exists(logo_path):
            self.logo = Image(source=logo_path, size_hint=(None, None), size=(140, 170))
            logo_anchor.add_widget(self.logo)
        root.add_widget(logo_anchor)

        # Title
        t1 = AnchorLayout(anchor_x='center', size_hint_y=None, height=45)
        t1.add_widget(Label(text="SkINz BoT Apk", font_size=sp(26), bold=True,
                            color=(0.0, 0.9, 0.5, 1), halign='center',
                            size_hint=(None, None), width=380))
        root.add_widget(t1)

        # Subtitle
        t2 = AnchorLayout(anchor_x='center', size_hint_y=None, height=28)
        t2.add_widget(Label(text="PROXY EDITION v5", font_size=sp(13),
                            color=(0.6, 0.6, 0.8, 1), halign='center',
                            size_hint=(None, None), width=300))
        root.add_widget(t2)

        # Spacer
        root.add_widget(Widget(size_hint_y=0.02))

        # Password field
        pw_anchor = AnchorLayout(anchor_x='center', size_hint_y=None, height=55)
        self.pw_input = TextInput(hint_text="  Enter Password...", password=True, multiline=False,
                                  font_size=sp(16),
                                  background_color=(0.12, 0.12, 0.2, 1),
                                  foreground_color=(0.9, 0.9, 0.95, 1),
                                  cursor_color=(0.0, 0.9, 0.5, 1),
                                  size_hint=(0.82, None), height=55,
                                  padding=(20, 15), write_tab=False)
        pw_anchor.add_widget(self.pw_input)
        self.pw_anchor = pw_anchor
        root.add_widget(pw_anchor)

        # Spacer
        root.add_widget(Widget(size_hint_y=0.02))

        # Login button
        btn_anchor = AnchorLayout(anchor_x='center', size_hint_y=None, height=55)
        self.login_btn = Button(text="LOGIN", font_size=sp(18), bold=True,
                                color=(1, 1, 1, 1),
                                background_color=(0.0, 0.7, 0.38, 1),
                                size_hint=(0.82, None), height=55)
        self.login_btn.bind(on_press=self.check_pw)
        btn_anchor.add_widget(self.login_btn)
        root.add_widget(btn_anchor)

        # Error label
        err_anchor = AnchorLayout(anchor_x='center', size_hint_y=None, height=28)
        self.err_label = Label(text="Wrong password! Try again.", font_size=sp(12),
                               color=(1, 0.3, 0.3, 1), halign='center', opacity=0,
                               size_hint=(None, None), width=300)
        err_anchor.add_widget(self.err_label)
        root.add_widget(err_anchor)

        # Push contact down
        root.add_widget(Widget(size_hint_y=0.08))

        # Contact
        c1 = AnchorLayout(anchor_x='center', size_hint_y=None, height=25)
        c1.add_widget(Label(text="For Contact Admin", font_size=sp(13),
                            color=(0.5, 0.5, 0.7, 1), halign='center',
                            size_hint=(None, None), width=300))
        root.add_widget(c1)

        c2 = AnchorLayout(anchor_x='center', size_hint_y=None, height=30)
        c2.add_widget(Label(text="InNstGrAm  @skinz_king", font_size=sp(15), bold=True,
                            color=(0.9, 0.4, 0.6, 1), halign='center',
                            size_hint=(None, None), width=300))
        root.add_widget(c2)

        # Bottom spacer
        root.add_widget(Widget(size_hint_y=0.08))

        # Version
        v = AnchorLayout(anchor_x='center', size_hint_y=None, height=22)
        v.add_widget(Label(text="v5.0 | 2026", font_size=sp(10),
                           color=(0.3, 0.3, 0.5, 1), halign='center',
                           size_hint=(None, None), width=300))
        root.add_widget(v)

        self.add_widget(root)

    def check_pw(self, instance):
        if self.pw_input.text == APP_PASSWORD:
            self.err_label.opacity = 0
            self.manager.current = 'main'
        else:
            self.err_label.opacity = 1
            a = Animation(pos_hint={'center_x': 0.45}, duration=0.05)
            a += Animation(pos_hint={'center_x': 0.55}, duration=0.05)
            a += Animation(pos_hint={'center_x': 0.5}, duration=0.05)
            a.start(self.pw_anchor)


class MainScreen(Screen):
    def __init__(self, **kwargs):
        super(MainScreen, self).__init__(**kwargs)
        self.name = 'main'
        self.proxy = None
        self.proxy_running = False
        self.proxy_host = "127.0.0.1"
        self.proxy_port = 3000

        # Root
        root = BoxLayout(orientation='vertical')

        # Header background widget
        hdr_bg = Widget(size_hint_y=None, height=65)
        make_bg(hdr_bg, (0.08, 0.08, 0.15, 1))
        # Green line under header
        hdr_line = Widget(size_hint_y=None, height=3)
        make_bg(hdr_line, (0.0, 0.8, 0.4, 0.8))

        # Header text
        hdr_text = AnchorLayout(anchor_x='center', anchor_y='center', size_hint_y=None, height=65)
        hdr_inner = BoxLayout(orientation='vertical', size_hint_y=None, height=65, spacing=2)
        hdr_inner.add_widget(Widget(size_hint_y=0.15))
        hdr_inner.add_widget(Label(text="SkINz BoT Apk", font_size=sp(22), bold=True,
                                  color=(0.0, 0.9, 0.5, 1), halign='center',
                                  size_hint_y=None, height=30))
        hdr_inner.add_widget(Label(text="PROXY CONTROL PANEL", font_size=sp(10),
                                  color=(0.5, 0.5, 0.7, 1), halign='center',
                                  size_hint_y=None, height=20))
        hdr_inner.add_widget(Widget(size_hint_y=0.15))
        hdr_text.add_widget(hdr_inner)

        # Content area
        content = BoxLayout(orientation='vertical', padding=15, spacing=10)

        # Status box background
        st = FloatLayout(size_hint_y=None, height=75)
        make_bg(st, (0.1, 0.1, 0.18, 1))

        st_inner = BoxLayout(orientation='vertical', size_hint_y=None, height=75,
                             spacing=3, padding=10, pos=(0, 0))
        st_row = BoxLayout(orientation='horizontal', size_hint_y=None, height=30)
        st_row.add_widget(Widget(size_hint_x=0.1))
        self.status_icon = Label(text="\u25cf", font_size=sp(22), color=(1, 0.3, 0.3, 1),
                                 size_hint_x=None, width=35, halign='center')
        st_row.add_widget(self.status_icon)
        self.status_lbl = Label(text="Proxy: STOPPED", font_size=sp(16), bold=True,
                                color=(1, 0.3, 0.3, 1), halign='center')
        st_row.add_widget(self.status_lbl)
        st_row.add_widget(Widget(size_hint_x=0.1))
        st_inner.add_widget(st_row)
        self.info_lbl = Label(text="Port: 3000 | Socks5 Ready", font_size=sp(11),
                              color=(0.5, 0.5, 0.7, 1), halign='center',
                              size_hint_y=None, height=25)
        st_inner.add_widget(self.info_lbl)
        st.add_widget(st_inner)
        content.add_widget(st)

        # Start button
        self.start_btn = Button(text="\u25b6  START PROXY", font_size=sp(18), bold=True,
                                color=(1, 1, 1, 1),
                                background_color=(0.0, 0.7, 0.38, 1),
                                size_hint_y=None, height=58)
        self.start_btn.bind(on_press=self.toggle_proxy)
        content.add_widget(self.start_btn)

        # Stop button
        self.stop_btn = Button(text="\u25a0  STOP PROXY", font_size=sp(18), bold=True,
                               color=(1, 1, 1, 1),
                               background_color=(0.75, 0.2, 0.2, 1),
                               size_hint_y=None, height=58)
        self.stop_btn.bind(on_press=self.stop_proxy)
        self.stop_btn.disabled = True
        content.add_widget(self.stop_btn)

        # Log title
        content.add_widget(Label(text="  CONNECTION LOG", font_size=sp(13), bold=True,
                                 color=(0.6, 0.6, 0.8, 1), halign='left',
                                 size_hint_y=None, height=25))

        # Log scroll
        scroll = ScrollView(size_hint=(1, 0.25),
                            bar_width=dp(4), bar_color=(0, 0.8, 0.4, 0.5),
                            scroll_type=['bars', 'content'], do_scroll_x=False)

        self.log_input = TextInput(text="Waiting to start proxy...\n", readonly=True, multiline=True,
                                   font_size=sp(11),
                                   background_color=(0.08, 0.08, 0.14, 1),
                                   foreground_color=(0.4, 0.8, 0.5, 1),
                                   cursor_color=(0, 0, 0, 0),
                                   cursor_blink=False, use_bubble=False, use_handles=False,
                                   do_wrap=True, size_hint_y=None, height=400)
        scroll.add_widget(self.log_input)
        content.add_widget(scroll)

        # Info box background
        ib = FloatLayout(size_hint_y=None, height=85)
        make_bg(ib, (0.1, 0.1, 0.18, 1))

        ib_inner = BoxLayout(orientation='vertical', size_hint_y=None, height=85,
                             spacing=2, padding=10, pos=(0, 0))
        ib_inner.add_widget(Label(text="QUICK INFO", font_size=sp(12), bold=True,
                                 color=(0.0, 0.8, 0.5, 1), halign='center',
                                 size_hint_y=None, height=22))
        ib_inner.add_widget(Label(text="Socks5: 127.0.0.1:3000\nUser: bot | Pass: bot\nType /help in game for commands",
                                 font_size=sp(11), color=(0.6, 0.6, 0.8, 1), halign='center',
                                 size_hint_y=None, height=55))
        ib.add_widget(ib_inner)
        content.add_widget(ib)

        # Bottom spacer
        content.add_widget(Widget(size_hint_y=0.02))

        root.add_widget(hdr_bg)
        root.add_widget(hdr_line)
        root.add_widget(hdr_text)
        root.add_widget(content)

        self.add_widget(root)

    def add_log(self, msg):
        def _add(dt):
            from datetime import datetime
            ts = datetime.now().strftime("%H:%M:%S")
            self.log_input.text += f"[{ts}] {msg}\n"
            self.log_input.cursor = (0, len(self.log_input.text))
        Clock.schedule_once(_add, 0)

    def toggle_proxy(self, instance):
        if self.proxy_running:
            self.stop_proxy()
        else:
            # Show VPN confirmation popup
            self._show_vpn_popup()

    def _show_vpn_popup(self):
        popup = VpnPopup(
            proxy_host=self.proxy_host,
            proxy_port=self.proxy_port,
            on_confirm=self.start_proxy,
            on_cancel=None
        )
        self.add_widget(popup)

    def start_proxy(self):
        from proxy_engine import Proxy
        self.proxy = Proxy(callback_log=self.add_log)
        self.proxy_running = True

        self.status_lbl.text = "Proxy: RUNNING"
        self.status_lbl.color = (0.0, 1.0, 0.5, 1)
        self.status_icon.color = (0.0, 1.0, 0.3, 1)
        self.start_btn.text = "\u25cf  PROXY ACTIVE"
        self.start_btn.disabled = True
        self.stop_btn.disabled = False
        self.info_lbl.text = "Port: 3000 | Connected"

        self.add_log(f"Starting Socks5 Proxy on {self.proxy_host}:{self.proxy_port}...")
        self.add_log(f"VPN Proxy activated successfully!")

        t = threading.Thread(target=self.proxy.run_proxy,
                             args=(self.proxy_host, self.proxy_port), daemon=True)
        t.start()

    def stop_proxy(self, instance=None):
        if self.proxy:
            self.proxy.stop_proxy()
            self.proxy = None
        self.proxy_running = False

        self.status_lbl.text = "Proxy: STOPPED"
        self.status_lbl.color = (1, 0.3, 0.3, 1)
        self.status_icon.color = (1, 0.3, 0.3, 1)
        self.start_btn.text = "\u25b6  START PROXY"
        self.start_btn.disabled = False
        self.stop_btn.disabled = True
        self.info_lbl.text = "Port: 3000 | Socks5 Ready"

        self.add_log("VPN Proxy disconnected.")


class SkINzBoTApp(App):
    def build(self):
        self.title = "SkINz BoT Apk"
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logo.jpg')
        if os.path.exists(logo_path):
            self.icon = logo_path
        sm = ScreenManager(transition=FadeTransition(duration=0.4))
        sm.add_widget(LoginScreen())
        sm.add_widget(MainScreen())
        return sm

    def on_stop(self):
        for s in self.root.screens:
            if hasattr(s, 'proxy') and s.proxy:
                s.proxy.stop_proxy()
        return True


if __name__ == '__main__':
    SkINzBoTApp().run()
