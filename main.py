from frontend import init_ui
from nicegui import ui

def main():
    init_ui()
    ui.run(title='Local AI Alt Text')

if __name__ in {"__main__", "__mp_main__"}:
    main()
