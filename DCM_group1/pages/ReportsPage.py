from datetime import datetime
from tkinter import ttk
import tkinter as tk

APP_VERSION = "1.0"
DCM_SERIAL = "DCM-001"
DEVICE_MODEL = "FRDM-K64F Pacemaker"

PARAM_LABELS = {
    'paceMode': 'Pacing Mode',
    'lowRlimit': 'Lower Rate Limit',
    'uppRLimit': 'Upper Rate Limit',
    'atrAmp': 'Atrial Amplitude',
    'aPulseW': 'Atrial Pulse Width',
    'atSens': 'Atrial Sensitivity',
    'aRP': 'Atrial Refractory Period',
    'ventAmp': 'Ventricular Amplitude',
    'ventPulseW': 'Ventricular Pulse Width',
    'ventSens': 'Ventricular Sensitivity',
    'vRP': 'Ventricular Refractory Period',
}

MODE_PARAMS = {
    'AOO': ['paceMode', 'lowRlimit', 'uppRLimit', 'atrAmp', 'aPulseW'],
    'AAI': ['paceMode', 'lowRlimit', 'uppRLimit', 'atrAmp', 'aPulseW', 'atSens', 'aRP'],
    'VOO': ['paceMode', 'lowRlimit', 'uppRLimit', 'ventAmp', 'ventPulseW'],
    'VVI': ['paceMode', 'lowRlimit', 'uppRLimit', 'ventAmp', 'ventPulseW', 'ventSens', 'vRP'],
}


class ReportsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        ttk.Label(
            self,
            text="Generate Reports"
        ).grid(row=0, column=0, columnspan=2, padx=10, pady=10)

        ttk.Button(
            self,
            text="Bradycardia Parameters Report",
            style='Accent.TButton',
            command=self.generateBradycardiaReport
        ).grid(row=1, column=0, columnspan=2, padx=10, pady=10)

        self.reportText = tk.Text(self, width=60, height=20, wrap=tk.WORD)
        self.reportText.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

        ttk.Button(
            self,
            text="Return Home",
            style='Accent.TButton',
            command=lambda: controller.moveToPage("HomePage")
        ).grid(row=10, column=0, columnspan=2, padx=10, pady=10)

        self.grid()

    def generateBradycardiaReport(self):
        user = self.controller.currUser
        mode = user.get('paceMode', 'AOO')
        pacemaker_id = user.get('pacemakerId') or 'N/A'
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        lines = [
            "Bradycardia Parameters Report",
            "==============================",
            f"Institution: McMaster University",
            f"Date and Time: {now}",
            f"Device Model: {DEVICE_MODEL}",
            f"Device Serial Number: {pacemaker_id}",
            f"DCM Serial Number: {DCM_SERIAL}",
            f"Application Version: {APP_VERSION}",
            f"Username: {user.get('username', 'N/A')}",
            "",
            "Programmable Parameters:",
        ]

        for key in MODE_PARAMS.get(mode, MODE_PARAMS['AOO']):
            label = PARAM_LABELS.get(key, key)
            value = user.get(key, 'N/A')
            lines.append(f"  {label}: {value}")

        self.reportText.delete('1.0', tk.END)
        self.reportText.insert(tk.END, '\n'.join(lines))
