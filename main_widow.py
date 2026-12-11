# -*- coding: utf-8 -*-
import customtkinter as ctk
import tkinter as tk
import webview  # For Live map and live feed windows
import subprocess
import time
import pygame  # For button click sound

from Daily_Costomer_Registration import CustomerRegistrationForm
from Driver_registration import DriverRegistrationForm
from Vehical_Registration import VehicleRegistrationForm
from Emergency import EmergencySystem
from emergency_alert import EmergencyAlertUI, alerts
from route_optimization import RouteOptimizationUI
import vehicle_management
from Fuel_estimation import FuelEstimationTable
from driver_payroll import PayrollSystem
from reports import VehicleReportApp
from profit_and_loss import ProfitLossUI

# -------------------------------------------------------------------
def start_flask():
    flask_process = subprocess.Popen(["python", "flask_app.py"])
    time.sleep(5)  # Give Flask time to start
    return flask_process

# -------------------------------------------------------------------
pygame.mixer.init()
try:
    click_sound = pygame.mixer.Sound("button_sound.wav")
except pygame.error as e:
    print(f"Error loading sound: {e}")
    click_sound = None

def play_click_sound():
    if click_sound:
        click_sound.play()

# -------------------------------------------------------------------
class TransportEYEApp(ctk.CTk):
    def __init__(self, flask_proc):
        super().__init__()
        self.flask_process = flask_proc
        self.title("TransportEYE - Admin")
        self.geometry("1000x600")
        self.minsize(900, 550)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        self.after(10, self.maximize_window)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar Frame
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=10)
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        self.logo_label = ctk.CTkLabel(
            self.sidebar, text="🚚 TransportEYE", font=("Arial", 18, "bold")
        )
        self.logo_label.pack(pady=(20, 10))

        # Navigation Buttons
        self.vehicles_button = ctk.CTkButton(
            self.sidebar, text="Vehicles", 
            text_color="black", command=lambda: [play_click_sound(), self.show_vehicles()]
        )
        self.vehicles_button.pack(pady=5, padx=10, fill="x")

        self.live_feed_button = ctk.CTkButton(
            self.sidebar, text="Vehicles Live Feed", 
            text_color="black", command=lambda: [play_click_sound(), self.show_live_feed()]
        )
        self.live_feed_button.pack(pady=5, padx=10, fill="x")

        self.map_button = ctk.CTkButton(
            self.sidebar, text="Live Map", 
            text_color="black", command=lambda: [play_click_sound(), self.show_map()]
        )
        self.map_button.pack(pady=5, padx=10, fill="x")

        self.fuel_button = ctk.CTkButton(
            self.sidebar, text="Fuel Estimation",
            text_color="black", command=lambda: [play_click_sound(), self.show_fuel()]
        )
        self.fuel_button.pack(pady=5, padx=10, fill="x")

        self.payroll_button = ctk.CTkButton(
            self.sidebar, text="Driver Payroll",
            text_color="black", command=lambda: [play_click_sound(), self.show_payroll()]
        )
        self.payroll_button.pack(pady=5, padx=10, fill="x")

        self.routes_button = ctk.CTkButton(
            self.sidebar, text="Optimal Routes",
            text_color="black", command=lambda: [play_click_sound(), self.show_routes()]
        )
        self.routes_button.pack(pady=5, padx=10, fill="x")

        self.emergency_button = ctk.CTkButton(
            self.sidebar, text="Emergency Alerts",
            text_color="black", command=lambda: [play_click_sound(), self.show_emergency()]
        )
        self.emergency_button.pack(pady=5, padx=10, fill="x")

        self.profit_button = ctk.CTkButton(
            self.sidebar, text="Profit & Loss Report",
            text_color="black", command=lambda: [play_click_sound(), self.show_profit()]
        )
        self.profit_button.pack(pady=5, padx=10, fill="x")

        self.reports_button = ctk.CTkButton(
            self.sidebar, text="Reports", text_color="black",
            command=lambda: [play_click_sound(), self.show_reports()]
        )
        self.reports_button.pack(pady=5, padx=10, fill="x")

        # ✅ Register New Driver / Vehicle / Customer Buttons
        self.register_driver_button = ctk.CTkButton(
            self.sidebar, text="Register Driver",
            text_color="black", hover_color="#e6e6e6",
            command=lambda: [play_click_sound(), self.register_driver()]
        )
        self.register_driver_button.pack(pady=(10, 10), padx=10, fill="x")

        self.register_vehicle_button = ctk.CTkButton(
            self.sidebar, text="Add Vehicle",
            text_color="black", hover_color="#e6e6e6",
            command=lambda: [play_click_sound(), self.register_vehical()]
        )
        self.register_vehicle_button.pack(pady=(5, 10), padx=10, fill="x")

        self.permanent_customer_button = ctk.CTkButton(
            self.sidebar, text="Permanent Customer",
            text_color="black", hover_color="#e6e6e6",
            command=lambda: [play_click_sound(), self.parmanant_Customer()]
        )
        self.permanent_customer_button.pack(pady=(5, 10), padx=10, fill="x")

        self.analysis_button = ctk.CTkButton(
            self.sidebar, text="Emergency", fg_color="#FFFF00",
            text_color="black", command=lambda: [play_click_sound(), self.show_analysis()]
        )
        self.analysis_button.pack(pady=5, padx=10, fill="x")

        self.logout_button = ctk.CTkButton(
            self.sidebar, text="Logout 🔒", fg_color="red", hover_color="#cc0000",
            command=lambda: [play_click_sound(), self.on_closing()]
        )
        self.logout_button.pack(pady=(5, 10), padx=10, fill="x")

        # Content Frame
        self.content_frame = ctk.CTkFrame(self, corner_radius=10)
        self.content_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        # ---------------- Top-right Bus Tracking Button ----------------
        self.bus_tracking_button = ctk.CTkButton(
            self, text="Bus Tracking 🚍", fg_color="#FFA500", text_color="black",
            command=lambda: [play_click_sound(), self.start_bus_tracking()]
        )
        self.bus_tracking_button.place(relx=0.95, rely=0.02, anchor="ne")

        # Default UI
        self.show_vehicles()

    def maximize_window(self):
        self.state("zoomed")
        if self.tk.call("tk", "windowingsystem") == "aqua":
            self.attributes("-fullscreen", True)

    # ----------------- Sidebar Command Methods -----------------
    def show_map(self):
        webview.create_window("Live Tracking Map", "http://127.0.0.1:5000/", width=800, height=600)
        webview.start()

    def show_live_feed(self):
        webview.create_window("All Vehicle Live Feed", "http://127.0.0.1:5000/admin_feed", width=900, height=600)
        webview.start()

    def show_vehicles(self):
        self.clear_content()
        vm = vehicle_management.AllRoutes(self.content_frame)
        vm.pack(fill="both", expand=True)

    def show_analysis(self):
        self.clear_content()
        data_ui = EmergencySystem(self.content_frame)
        data_ui.pack(fill="both", expand=True)

    def show_fuel(self):
        self.clear_content()
        fuel_table = FuelEstimationTable(self.content_frame)
        fuel_table.pack(fill="both", expand=True)

    def show_payroll(self):
        self.clear_content()
        payroll_table = PayrollSystem(self.content_frame)
        payroll_table.pack(fill="both", expand=True)

    def show_routes(self):
        self.clear_content()
        route_ui = RouteOptimizationUI(self.content_frame)
        route_ui.pack(fill="both", expand=True)

    def show_emergency(self):
        self.clear_content()
        emergency_ui = EmergencyAlertUI(self.content_frame, alerts)
        emergency_ui.pack(fill="both", expand=True)

    def show_profit(self):
        self.clear_content()
        profit_ui = ProfitLossUI(self.content_frame)
        profit_ui.pack(fill="both", expand=True)

    def show_reports(self):
        self.clear_content()
        reports_ui = VehicleReportApp(master=self.content_frame)
        reports_ui.pack(fill="both", expand=True)

    # ----------------- Registration Methods -----------------
    def register_driver(self):
        self.clear_content()
        driver_form = DriverRegistrationForm(self.content_frame)
        driver_form.pack(fill="both", expand=True)
    
    def register_vehical(self):
        self.clear_content()
        vehicle_form = VehicleRegistrationForm(self.content_frame)
        vehicle_form.pack(fill="both", expand=True)
    
    def parmanant_Customer(self):
        self.clear_content()
        customer_form = CustomerRegistrationForm(self.content_frame)
        customer_form.pack(fill="both", expand=True)

    # ----------------- Bus Tracking Method -----------------
    def start_bus_tracking(self):
        self.clear_content()
        try:
            # Launch Bus Tracking Python script
            subprocess.Popen(["python", "bus_tracking.py"])
            
            tracking_label = ctk.CTkLabel(
                self.content_frame, text="Bus Tracking Started!", font=("Arial", 24, "bold")
            )
            tracking_label.pack(pady=50)
        except Exception as e:
            error_label = ctk.CTkLabel(
                self.content_frame, text=f"Error starting Bus Tracking: {e}",
                font=("Arial", 16), text_color="red"
            )
            error_label.pack(pady=50)

    # ----------------- Utility Methods -----------------
    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def on_closing(self):
        if self.flask_process:
            self.flask_process.terminate()
        self.destroy()

# -------------------------------------------------------------------
def animate_text(label, text, delay=150, index=0):
    if index <= len(text):
        label.config(text=text[:index])
        label.after(delay, animate_text, label, text, delay, index + 1)

# -------------------------------------------------------------------
if __name__ == "__main__":
    flask_proc = start_flask()

    # Splash Screen
    splash_root = tk.Tk()
    splash_root.overrideredirect(True)
    splash_root.configure(bg="black")
    splash_width, splash_height = 600, 400
    screen_width = splash_root.winfo_screenwidth()
    screen_height = splash_root.winfo_screenheight()
    x = (screen_width - splash_width) // 2
    y = (screen_height - splash_height) // 2
    splash_root.geometry(f"{splash_width}x{splash_height}+{x}+{y}")

    header_label = tk.Label(splash_root, text="Welcome to TransportEye",
                            font=("Arial", 32, "bold"), bg="black", fg="white")
    header_label.pack(side="top", pady=(20, 10))

    subtitle_label = tk.Label(splash_root, text="Efficient Transporting Maximum profits",
                              font=("Arial", 20), bg="black", fg="white")
    subtitle_label.pack(side="top", pady=(0, 10))

    animated_footer = tk.Label(splash_root, text="", font=("Arial", 20, "italic"),
                               bg="black", fg="yellow")
    animated_footer.pack(side="bottom", pady=(10, 20))
    animate_text(animated_footer, "Developed by Amir and its team", delay=100)

    splash_root.after(4000, splash_root.destroy)
    splash_root.mainloop()

    app = TransportEYEApp(flask_proc=flask_proc)
    app.protocol("WM_DELETE_WINDOW", app.on_closing)
    app.mainloop()