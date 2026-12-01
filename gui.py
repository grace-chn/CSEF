# User interface
import metpy
from tkinter import *
from tkinter import ttk
from functools import partial
import matplotlib.pyplot as plt

# from backend import outputs

def downloadFile():
    print("test")

class WindowApplication(Tk):
    def __init__(self, outputs):
        super().__init__()
        self.outputs = outputs
        self.geometry('650x400')
        self.minsize(650, 400)
        self.title("CSEF Viewer")

        self.DateValue = ""
        self.RuntimeValue = ""
        self.ParameterKey = ""
        self.ParameterValue = None

        menubar = Menu(self)
        self.config(menu=menubar)
        menubar.add_command(label="Exit", command=self.destroy)
        menubar.add_command(label="Download", command=self.downloadFile)

        frame = Frame(self, width=550, height=300)
        frame.pack(fill="both", expand=True)
        
        title = Label(frame, text="CSEF Window Viewer - v.0.0.1")
        title.place(relx=0.5, rely=0.03, anchor='n')

        text1 = Label(frame, text="Enter Date (YYYYMMDD):")
        text1.place(relx=0.02, rely=0.2, anchor='w')
        self.dateBox = Entry(frame, width=20)
        self.dateBox.place(relx=0.395, rely=0.2, anchor='center')
        self.dateBox.bind("<Return>", self.on_date_enter)

        text2 = Label(frame, text="Select Run Time:")
        text2.place(relx=0.02, rely=0.3, anchor='w')
        self.timeRunOptions = ["00z", "06z", "12z", "18z"]
        self.timeRunCombo = ttk.Combobox(frame, values=self.timeRunOptions, state="readonly")
        self.timeRunCombo.set("Select a Time Run...")
        self.timeRunCombo.place(relx=0.29, rely=0.3, anchor='w')
        self.timeRunCombo.bind("<<TimeRunComboEvent>>", self.on_runtime_select)

        text3 = Label(frame, text="Select Member Parameter:")
        text3.place(relx=0.02, rely=0.4, anchor='w')

        self.dataOptions = {"2m Temperature: Min": ("temp", "min"), 
                            "2m Temperature: Max": ("temp", "max"), 
                            "2m Temperature: Mean": ("temp", "avg"), 
                            "Dew Point: Mean": ("dpt", "avg"),
                            "Reflectivity: Mean": ("ref", "mean")
                            }
        self.combo = ttk.Combobox(frame, values=list(self.dataOptions.keys()), state="readonly")
        self.combo.set("Select a dataset...")
        self.combo.place(relx=0.29, rely=0.4, anchor='w')
        self.combo.bind("<<DatasetComboEvent>>", self.on_dataset_select)

        self.run = ttk.Button(frame, text="RUN", command=self.on_run_enter)
        self.run.place(relx=0.7, rely=0.4, anchor="center")

    def on_run_enter(self, event=None):
        date_value = self.dateBox.get().strip()
        runtime_value = self.timeRunCombo.get()
        dataset_value = self.combo.get()
        dataparam_value = self.dataOptions.get(dataset_value)
        print(date_value, runtime_value, dataset_value, dataparam_value)

    def on_date_enter(self, event=None):
        self.DateValue = self.dateBox.get().strip()

    def on_runtime_select(self, event=None):
        self.RuntimeValue = self.timeRunCombo.get()

    def on_dataset_select(self, event=None):
        self.ParameterKey = self.combo.get()
        self.ParameterValue = self.dataOptions.get(self.ParameterKey)

    def downloadFile(self):
        print("test")

appSetup = WindowApplication("nil")
appSetup.mainloop()