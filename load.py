import tkinter as tk

from typing import Any, Callable
from pp20SystemStatus import PowerPlay20SystemStatus

type Entry = dict[str, Any]
type State = dict[str, Any]
type JournalFunc = Callable[[Entry], bool]
type PluginUI = tuple[tk.Widget, tk.Widget] | tk.Widget | None

class This:
    """Holds plugin globals."""
    def __init__(self):
        self.module: SystemScan = None
        self.journal_funcs: dict[str, JournalFunc] = {}

this = This()

def plugin_start3(plugin_dir: str) -> str:
    """
    Start the plugin.

    :param plugin_dir: Name of directory this was loaded from
    :return: Identifier string for this plugin
    """
    this.module = PowerPlay20SystemStatus()
    for fname in dir(this.module):
        func = getattr(this.module, fname, None)
        if fname.startswith('journal_') and callable(func):
            this.journal_funcs[fname[8:]] = func
    return this.module.load()

def plugin_stop() -> None:
    """Stop this plugin."""
    this.module.unload()
    this.module = None
    this.journal_entry = {}

def plugin_app(parent: tk.Frame) -> PluginUI:
    """Create TK widgets for the EDMarketConnector main window"""
    return this.module.create_ui(parent)

def journal_entry(
    cmdr: str,
    is_beta: bool,
    system: str | None,
    station: str | None,
    entry: Entry,
    state: State,
) -> None:
    """
    Handle a new Journal event.

    :param cmdr: Current commander name
    :param is_beta: Is the game currently in beta
    :param system: Current system, if known
    :param station: Current station, if any
    :param entry: The journal event
    :param state: More info about the commander, their ship and their cargo
    """
    func = this.journal_funcs.get(entry["event"])
    if func and func(entry):
        this.module.update_ui()
