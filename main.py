from kivy.app import App
from kivy.uix.label import Label
from jnius import autoclass, cast, PythonJavaClass, java_method

Activity = autoclass('org.kivy.android.PythonActivity')
Context = autoclass('android.content.Context')
Build = autoclass('android.os.Build')
LP = autoclass('android.view.WindowManager$LayoutParams')
WM = autoclass('android.view.WindowManager')
Gravity = autoclass('android.view.Gravity')
LL = autoclass('android.widget.LinearLayout')
Btn = autoclass('android.widget.Button')
TV = autoclass('android.widget.TextView')
PF = autoclass('android.graphics.PixelFormat')
ME = autoclass('android.view.MotionEvent')
Settings = autoclass('android.provider.Settings')
Intent = autoclass('android.content.Intent')
Uri = autoclass('android.net.Uri')


class Drag(PythonJavaClass):
    __javainterfaces__ = ['android/view/View$OnTouchListener']
    __javacontext__ = 'app'

    def __init__(self, params, wm):
        super().__init__()
        self.p = params
        self.wm = wm
        self.dx = 0
        self.dy = 0

    @java_method('(Landroid/view/View;Landroid/view/MotionEvent;)Z')
    def onTouch(self, v, e):
        a = e.getAction()
        if a == ME.ACTION_DOWN:
            self.dx = int(e.getRawX() - self.p.x)
            self.dy = int(e.getRawY() - self.p.y)
        elif a == ME.ACTION_MOVE:
            self.p.x = int(e.getRawX() - self.dx)
            self.p.y = int(e.getRawY() - self.dy)
            self.wm.updateViewLayout(self.root, self.p)
        return False


class SandZApp(App):
    def build(self):
        return Label(text='SandZ\n\nВернись в игру,\nменю поверх окон.', halign='center')

    def on_start(self):
        act = Activity.mActivity
        if not Settings.canDrawOverlays(act):
            i = Intent('android.settings.action.MANAGE_OVERLAY_PERMISSION',
                       Uri.parse('package:' + act.getPackageName()))
            act.startActivity(i)
        self.overlay()

    def overlay(self):
        act = Activity.mActivity
        wm = cast('android.view.WindowManager', act.getSystemService(Context.WINDOW_SERVICE))
        typ = 2038 if Build.VERSION.SDK_INT >= 26 else 2002
        p = LP(LP.WRAP_CONTENT, LP.WRAP_CONTENT, typ,
               LP.FLAG_NOT_FOCUSABLE | LP.FLAG_LAYOUT_NO_LIMITS, PF.TRANSLUCENT)
        p.gravity = Gravity.TOP | Gravity.START
        p.x, p.y = 40, 300

        root = LL(act)
        root.setOrientation(1)
        root.setBackgroundColor(0xCC121212)

        head = TV(act)
        head.setText('SANdZ  [x]')
        head.setTextColor(0xFF3CE07B)
        head.setPadding(24, 12, 24, 12)

        menu = LL(act)
        menu.setOrientation(1)
        menu.setVisibility(8)

        size = [13]

        def add(name, cb):
            b = Btn(act)
            b.setText(name)
            b.setTextSize(size[0])
            b.setOnClickListener(lambda v: cb())
            menu.addView(b)

        def big():
            size[0] += 3
            for i in range(menu.getChildCount()):
                menu.getChildAt(i).setTextSize(size[0])
            head.setTextSize(size[0])

        def small():
            size[0] = max(8, size[0] - 3)
            for i in range(menu.getChildCount()):
                menu.getChildAt(i).setTextSize(size[0])
            head.setTextSize(size[0])

        def close():
            try:
                wm.removeView(root)
            except Exception:
                pass
            act.finish()

        def toggle():  
        menu.setVisibility(0 if menu.getVisibility() == 8 else 8)

        add('Размер +', big)
        add('Размер -', small)
        add('Закрыть', close)

        head.setOnClickListener(lambda v: toggle())

        root.addView(head)
        root.addView(menu)
        wm.addView(root, p)

        d = Drag(p, wm)
        d.root = root
        head.setOnTouchListener(d)
        self._d = d


SandZApp().run()
