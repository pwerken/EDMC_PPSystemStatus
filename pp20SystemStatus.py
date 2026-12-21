import logging
import tkinter as tk

from config import appname, user_agent

class PowerPlay20SystemStatus:

    def __init__(self):
        self.reset_data()
        self.logger = logging.getLogger(f'{appname}.{__class__.__name__}')

    def load(self):
        return 'PowerPlay System Status'

    def unload(self):
        return

    def create_ui(self, parent):
        self.parent = parent
        self.widget = tk.Label(parent, justify=tk.LEFT, anchor=tk.W)
        return self.widget

    def update_ui(self):
        if self.power:
            self.widget['text'] = f'{self.power}, {self.state}\n'
            self.widget['text'] += f'{100*self.progress:07.4f}%'
            self.widget['text'] += f' (-{self.under:,} / +{self.reinf:,})'
            self.parent.grid()
            return
        if self.state:
            self.widget['text'] = f'{self.state}'
            for c in self.conflict:
                self.widget['text'] += f'\n{100*c["ConflictProgress"]:07.4f}% {c["Power"]}'
            self.parent.grid()
            return
        self.parent.grid_remove()

    def journal_StartUp(self, entry):
        self.reset_data()
        if entry.get('ControllingPower'):
            self.power = entry.get('ControllingPower')
            self.state = entry.get('PowerplayState')
            self.progress = entry.get('PowerplayStateControlProgress', 0)
            self.under = entry.get('PowerplayStateUndermining', 0)
            self.reinf = entry.get('PowerplayStateReinforcement', 0)

        if entry.get('PowerplayConflictProgress'):
            self.state = 'Contested'
            self.conflict = entry.get('PowerplayConflictProgress', 0)
            self.conflict.sort(key=self.conflict_sort_order)

        # correct for the bug in the negative controle points
        if self.progress > 4000:
            if self.state == 'Exploited':
                self.progress -= 2**32 / 349999
            elif self.state == 'Fortified':
                self.progress -= 2**32 / 650000
            elif self.state == 'Stronghold':
                self.progress -= 2**32 / 1000000

        return True

    def journal_Location(self, entry):
        return self.journal_StartUp(entry)

    def journal_FSDJump(self, entry):
        return self.journal_StartUp(entry)

    def journal_CarrierJump(self, entry):
        return self.journal_StartUp(entry)

    def journal_StartJump(self, entry):
        if entry['JumpType'] == 'Hyperspace':
            self.reset_data()
        return True

    def reset_data(self):
        self.power = None
        self.state = None
        self.progress = 0
        self.reinf = 0
        self.under = 0
        self.conflict = {}

    def conflict_sort_order(self, v):
        return [100 - v["ConflictProgress"], v["Power"]]
