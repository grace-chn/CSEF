# User interface
import metpy
from tkinter import *
from tkinter import ttk
from functools import partial
import matplotlib.pyplot as plt
import backend

def downloadFile():
    print("test")

class WindowApplication(Tk):
    def __init__(self):
        super().__init__()
        self.geometry('950x800')
        self.minsize(950, 800)
        self.title("CSEF Viewer")

        self.DateValue = ""
        self.RuntimeValue = ""
        self.ParameterKey = ""
        self.ParameterValue = None

        menubar = Menu(self)
        self.config(menu=menubar)
        menubar.add_command(label="Exit", command=self.destroy)
        menubar.add_command(label="Download", command=self.downloadFile)

        main_frame = Frame(self, padx=10, pady=8)
        main_frame.pack(fill="both", expand=True)

        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(0, weight=0) # top
        main_frame.rowconfigure(1, weight=1) # image
        main_frame.rowconfigure(2, weight=0) # bottom

        self.main_frame = main_frame

        self.top_bar_frame(main_frame)
        
        # title = Label(frame, text="CSEF Window Viewer - v.0.0.1")
        # title.grid(row=0,column=3,columnspan=2,sticky='n')

    def top_bar_frame(self, parent):
        top_bar = Frame(parent)
        top_bar.grid(row=0,column=0,sticky="ew",pady=(0,6))

        top_bar.columnconfigure(0, weight=1, minsize=120)
        top_bar.columnconfigure(1, weight=1, minsize=120)
        top_bar.columnconfigure(2, weight=1, minsize=160)
        top_bar.columnconfigure(3, weight=2)
        top_bar.columnconfigure(4, weight=0)

        self.dateBox = Entry(top_bar)
        self.dateBox.insert(0, 'Enter Date (YYYYMMDD)...')
        self.dateBox.grid(row=0,column=0,sticky='ew')
        self.dateBox.bind("<FocusIn>", lambda args: self.dateBox.delete('0', 'end'))
        self.dateBox.bind("<Return>", self.on_date_enter)

        self.timeRunOptions = ["00z", "06z", "12z", "18z"]
        self.timeRunCombo = ttk.Combobox(top_bar, values=self.timeRunOptions, state="readonly")
        self.timeRunCombo.set("Select a Time Run...")
        self.timeRunCombo.grid(row=0, column=1, sticky='ew')
        self.timeRunCombo.bind("<<ComboboxSelected>>", self.on_runtime_select)

        self.dataOptions = {"2m Temperature: Min": ("temp", "min"), 
                            "2m Temperature: Max": ("temp", "max"), 
                            "2m Temperature: Mean": ("temp", "avg"), 
                            "Dew Point: Mean": ("dpt", "avg"),
                            "Reflectivity: Mean": ("ref", "mean")
                            }
        self.combo = ttk.Combobox(top_bar, values=list(self.dataOptions.keys()), state="readonly")
        self.combo.set("Select a dataset...")
        self.combo.grid(row=0,column=2,sticky='ew')
        self.combo.bind("<<ComboboxSelected>>", self.on_dataset_select)

        self.run = ttk.Button(top_bar, text="RUN", command=self.on_run_enter)
        self.run.grid(row=0,column=4,sticky='e')

    def middle_bar_image(self, parent):
        image_container = Frame(parent, bd=2, relief='flat', bg='red')
        image_container.grid(row=1, column=0, sticky="nsew")
        image_container.columnconfigure(0, weight=1)
        image_container.rowconfigure(0, weight=1)

        self.generated_plot = Canvas(image_container, bg="navy blue")
        self.generated_plot.grid(row=0, column=0, sticky="nsew")

        # self.generated_plot.bind("<Configure>", self.resize_plot)

    def bottom_bar_runtime_buttons(self, parent):
        background_frame = Frame(parent)
        background_frame.grid(row=2, column=0, sticky="s", pady=(4, 0))

        runtime_buttons = [f'{i:02d}' for i in range(49)]
        for column_num, button in enumerate(runtime_buttons):
            background_frame.columnconfigure(column_num, weight=1, uniform="bottom_strip")
            b = Button(background_frame, text=button, command=partial(lambda label: print("Clicked a button!")))
            b.grid(row=0, column=column_num, sticky="ew", padx=1)

    def on_run_enter(self, event=None):
        date_value = int(self.dateBox.get().strip()) # str -> int
        runtime_value = self.timeRunCombo.get() # str
        runtime_value = int(runtime_value[:-1]) # str -> int
        dataset_value = self.combo.get() # str
        dataparam_value = self.dataOptions.get(dataset_value) # tuple

        backend.date = date_value
        backend.run = runtime_value

        backend.run_func()

        var_index, child = dataparam_value # eg. ('temp', 'max'), where 'temp' is the var_index, and 'max' is the child under 'temp' in the outputs table, this method should be good

        new_data = backend.outputs()[var_index][child]
        print(new_data)

        if len(str(date_value)) == 8:
            self.middle_bar_image(self.main_frame)
            self.bottom_bar_runtime_buttons(self.main_frame)
        else:
            print("Invalid format for the date. Please make sure it is formated as 'YYYYMMDD'.")

    def on_date_enter(self, event=None):
        self.DateValue = self.dateBox.get().strip()

    def on_runtime_select(self, event=None):
        self.RuntimeValue = self.timeRunCombo.get()

    def on_dataset_select(self, event=None):
        self.ParameterKey = self.combo.get()
        self.ParameterValue = self.dataOptions.get(self.ParameterKey)

    def downloadFile(self):
        print("test")

appSetup = WindowApplication()
appSetup.mainloop()