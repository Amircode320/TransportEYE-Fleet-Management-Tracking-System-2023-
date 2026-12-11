import customtkinter as ctk
import tkinter as tk
import random

class FuelEstimationTable(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="#2c3e50")
        # Frame को available space में फैलाने के लिए
        self.pack(fill="both", expand=True)
        
        # पूरा available space लेने के लिए canvas
        self.canvas = tk.Canvas(self, bg="#2c3e50", highlightthickness=0)
        self.canvas.pack(side="left", fill="both", expand=True)
        
        # Vertical scrollbar जोड़ें
        self.scrollbar = tk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.scrollbar.pack(side="right", fill="y")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        # Inner frame to hold table content
        self.table_frame = tk.Frame(self.canvas, bg="#2c3e50")
        self.table_window = self.canvas.create_window((0, 0), window=self.table_frame, anchor="nw")
        self.table_frame.bind(
            "<Configure>", 
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        self.canvas.bind("<Configure>", self.on_canvas_configure)
        
        # Table headers (fixed background color)
        headers = ["Vehicle Name", "Vehicle Number", "Fuel Efficiency (km/l)", "Condition", "Driver Name"]
        for col, header in enumerate(headers):
            header_label = ctk.CTkLabel(
                self.table_frame,
                text=header,
                font=("Roboto", 14, "bold"),
                text_color="white",
                fg_color="#34495e",  # हल्का header background
                corner_radius=5
            )
            header_label.grid(row=0, column=col, sticky="nsew", padx=4, pady=4)
            self.table_frame.grid_columnconfigure(col, weight=1)
        
        # रंगों की परिभाषा:
        # row_color1 और row_color2 alternate तरीके से उपयोग होंगे
        row_color1 = "#2c3e50"
        row_color2 = "#22303c"
        
        # 50 rows के लिए रैंडम data generate करें
        vehicle_names = ["Bus", "Taxi", "Truck", "Lorry", "Tempo", "Trailer", "Dumper", "Container"]
        driver_names = ["Ravi", "Amit", "Suresh", "Mohamed", "Rahul", "Vikram", "Sunil", "Deepak", "Rajesh", "Anil"]
        
        for r in range(1, 51):
            # alternate row color based on row number
            bg_color = row_color1 if r % 2 == 1 else row_color2
            
            veh_name = random.choice(vehicle_names)
            veh_number = str(random.randint(1000, 9999))
            fuel_eff = random.randint(5, 25)
            condition = random.choice(["Good", "Average", "Low"])
            driver = random.choice(driver_names)
            
            # Column 0: Vehicle Name (alternate row background)
            label0 = ctk.CTkLabel(
                self.table_frame,
                text=veh_name,
                font=("Roboto", 12),
                text_color="white",
                fg_color=bg_color, 
                corner_radius=5
            )
            label0.grid(row=r, column=0, sticky="nsew", padx=4, pady=4)
            
            # Column 1: Vehicle Number
            label1 = ctk.CTkLabel(
                self.table_frame,
                text=veh_number,
                font=("Roboto", 12),
                text_color="white",
                fg_color=bg_color,
                corner_radius=5
            )
            label1.grid(row=r, column=1, sticky="nsew", padx=4, pady=4)
            
            # Column 2: Fuel Efficiency (highlighted with constant color)
            label2 = ctk.CTkLabel(
                self.table_frame,
                text=str(fuel_eff),
                font=("Roboto", 12),
                text_color="white",
                fg_color="#d35400",   # Focused/highlighted column color
                corner_radius=5
            )
            label2.grid(row=r, column=2, sticky="nsew", padx=4, pady=4)
            
            # Column 3: Condition
            label3 = ctk.CTkLabel(
                self.table_frame,
                text=condition,
                font=("Roboto", 12),
                text_color="white",
                fg_color=bg_color,
                corner_radius=5
            )
            label3.grid(row=r, column=3, sticky="nsew", padx=4, pady=4)
            
            # Column 4: Driver Name
            label4 = ctk.CTkLabel(
                self.table_frame,
                text=driver,
                font=("Roboto", 12),
                text_color="white",
                fg_color=bg_color,
                corner_radius=5
            )
            label4.grid(row=r, column=4, sticky="nsew", padx=4, pady=4)
    
    def on_canvas_configure(self, event):
        """जब canvas का आकार बदलता है, तो inner frame का width canvas के बराबर सेट करें।"""
        canvas_width = event.width
        self.canvas.itemconfig(self.table_window, width=canvas_width)
