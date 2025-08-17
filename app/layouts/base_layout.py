import solara
import solara.lab as lab


@solara.component
def BaseLayout(children: list):  # List các components
    with solara.AppLayout() as layout:
        with solara.AppBar() as appbar:
            lab.ThemeToggle()

        with solara.Sidebar() as sidebar:
            solara.Text("Sidebar content here")

        with solara.Div() as content:
            content.add_children(children)
