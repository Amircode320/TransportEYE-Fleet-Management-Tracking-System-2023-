import customtkinter as ctk
from driverTab import DriverApp
from route import RouteOptimizerApp
from vehical import VehicleApp

class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("TransportEYE Dashboard")
        self.geometry("600x600")  # Height reduced to 700
        self.resizable(False, False)

        # 🔥 Blue Border Effect
        self.configure(border_color="#1E90FF", border_width=5)

        # 🔥 Initialize global data storage variables
        self.route_data = {}
        self.driver_data = {}
        self.vehicle_data = {}

        # Create Tabview for Tabs at the Top
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand=True)

        # Route Optimization Tab
        route_tab = self.tabview.add("Route Optimization")
        self.add_scrollable_content(route_tab, RouteOptimizerApp)

        # Driver Details Tab
        driver_tab = self.tabview.add("Driver Details")
        self.add_scrollable_content(driver_tab, DriverApp)

        # Vehicle Details Tab
        vehicle_tab = self.tabview.add("Vehicle Details")
        self.add_scrollable_content(vehicle_tab, VehicleApp)

    def add_scrollable_content(self, tab, AppClass):
        """Add a scrollbar to the given tab and load the content dynamically."""
        canvas = ctk.CTkCanvas(tab)
        scrollbar = ctk.CTkScrollbar(tab, command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        # Pass main_app reference here for data sharing
        content_frame = ctk.CTkFrame(canvas)
        app_instance = AppClass(master=content_frame, main_app=self)
        app_instance.pack(fill="both", expand=True)

        canvas.create_window((0, 0), window=content_frame, anchor="nw")
        content_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")  # Sets the dark mode
    ctk.set_default_color_theme("blue")  # Default theme
    app = MainApp()
    app.mainloop()