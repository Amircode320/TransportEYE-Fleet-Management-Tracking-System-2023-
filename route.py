from tkinter import messagebox, END
import os
import requests
import customtkinter as ctk
import threading

GOOGLE_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
Rout_details = {}

class RouteOptimizerApp(ctk.CTkFrame):
    def __init__(self, master=None, main_app=None):
        super().__init__(master, width=600, height=800)
        self.pack_propagate(False)  # Fix the frame size to 600x800
        self.main_app = main_app
        ctk.CTkLabel(self, text="Route Optimizer Page", font=("Arial", 22)).pack(pady=10)
        self.create_widgets()

    def create_widgets(self):
        input_frame = ctk.CTkFrame(self)
        input_frame.pack(pady=10, padx=10, fill="x")

        ctk.CTkLabel(input_frame, text="Source Location:", font=("Arial", 14)).grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.source_entry = ctk.CTkEntry(input_frame, width=250, font=("Arial", 14))
        self.source_entry.grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkLabel(input_frame, text="Destination Location:", font=("Arial", 14)).grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.destination_entry = ctk.CTkEntry(input_frame, width=250, font=("Arial", 14))
        self.destination_entry.grid(row=1, column=1, padx=5, pady=5)

        cost_frame = ctk.CTkFrame(self)
        cost_frame.pack(pady=10, padx=10, fill="x")

        ctk.CTkLabel(cost_frame, text="Fuel Efficiency (km/l):", font=("Arial", 13)).grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.fuel_efficiency_entry = ctk.CTkEntry(cost_frame, width=150, font=("Arial", 13))
        self.fuel_efficiency_entry.grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkLabel(cost_frame, text="Fuel Price per Liter (₹):", font=("Arial", 13)).grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.fuel_price_entry = ctk.CTkEntry(cost_frame, width=150, font=("Arial", 13))
        self.fuel_price_entry.grid(row=1, column=1, padx=5, pady=5)

        action_frame = ctk.CTkFrame(self)
        action_frame.pack(pady=10, padx=10, fill="x")

        self.find_route_button = ctk.CTkButton(action_frame, text="Find Route",text_color="black", command=self.start_route_thread, width=250)
        self.find_route_button.grid(row=0, column=0, padx=5, pady=5)

        self.set_route_button = ctk.CTkButton(action_frame, text="Next",text_color="black", command=self.set_route, width=250)
        self.set_route_button.grid(row=0, column=1, padx=5, pady=5)

        results_frame = ctk.CTkFrame(self)
        results_frame.pack(pady=10, padx=10, fill="both", expand=True)

        self.scrollable_results = ctk.CTkScrollableFrame(results_frame, width=580, height=400)
        self.scrollable_results.pack(fill="both", expand=True)

        self.result_text = ctk.CTkTextbox(self.scrollable_results, width=560, height=380, wrap="word", font=("Arial", 12))
        self.result_text.pack(pady=5, padx=5)

    def start_route_thread(self):
        thread = threading.Thread(target=self.get_route_details)
        thread.daemon = True
        thread.start()

    def get_route_details(self):
        global Rout_details
        source = self.source_entry.get().strip()
        destination = self.destination_entry.get().strip()
        fuel_efficiency = self.fuel_efficiency_entry.get().strip()
        fuel_price = self.fuel_price_entry.get().strip()

        if not source or not destination or not fuel_efficiency or not fuel_price:
            messagebox.showerror("Input Error", "Please fill all required fields!")
            return

        try:
            fuel_efficiency = float(fuel_efficiency)
            fuel_price = float(fuel_price)
        except ValueError:
            messagebox.showerror("Input Error", "Fuel efficiency and fuel price must be numeric values!")
            return

        try:
            directions_url = "https://maps.googleapis.com/maps/api/directions/json"
            params = {
                "origin": source,
                "destination": destination,
                "key": GOOGLE_API_KEY,
                "traffic_model": "best_guess",
                "departure_time": "now",
            }
            response = requests.get(directions_url, params=params)
            data = response.json()

            if data["status"] != "OK":
                messagebox.showerror("Error", f"Failed to fetch route: {data['status']}")
                return

            route = data["routes"][0]
            distance_km = route["legs"][0]["distance"]["value"] / 1000
            duration = route["legs"][0]["duration"]["text"]
            traffic_duration = route["legs"][0].get("duration_in_traffic", {}).get("text", "Unavailable")
            total_fuel_cost = (distance_km / fuel_efficiency) * fuel_price

            # Toll check
            tolls = 0
            toll_warning = False
            warnings = route.get("warnings", [])
            for warning in warnings:
                if "toll" in warning.lower():
                    toll_warning = True
                    tolls += 1

            for step in route["legs"][0]["steps"]:
                if "toll" in step["html_instructions"].lower():
                    tolls += 1

            self.route_data = {
                "Source": source,
                "Destination": destination,
                "Distance_km": round(distance_km, 2),
                "Estimated_Duration": duration,
                "Traffic_Duration": traffic_duration,
                "Fuel_Efficiency_km_per_l": fuel_efficiency,
                "Fuel_Price_per_litre": fuel_price,
                "Estimated_Fuel_Cost_Rs": round(total_fuel_cost, 2),
                "Number_of_Tolls": tolls,
                "Toll_Warning": toll_warning
            }

            # Display results
            self.result_text.delete(1.0, END)

            # Display route details in a structured format
            self.result_text.insert(END, "🔹 **Route Details** 🔹\n\n")
            self.result_text.insert(END, f"📍 Source: {self.route_data['Source']}\n")
            self.result_text.insert(END, f"📍 Destination: {self.route_data['Destination']}\n")
            self.result_text.insert(END, f"📏 Distance: {self.route_data['Distance_km']} km\n")
            self.result_text.insert(END, f"⏳ Estimated Duration: {self.route_data['Estimated_Duration']}\n")
            self.result_text.insert(END, f"🚦 Traffic Duration: {self.route_data['Traffic_Duration']}\n")
            self.result_text.insert(END, "---------------------------------\n")
            self.result_text.insert(END, "💰 **Cost Estimation** 💰\n\n")
            self.result_text.insert(END, f"⛽ Fuel Efficiency: {self.route_data['Fuel_Efficiency_km_per_l']} km/l\n")
            self.result_text.insert(END, f"💵 Fuel Price: ₹{self.route_data['Fuel_Price_per_litre']} per litre\n")
            self.result_text.insert(END, f"💸 Estimated Fuel Cost: ₹{self.route_data['Estimated_Fuel_Cost_Rs']}\n")
            self.result_text.insert(END, "---------------------------------\n")
            self.result_text.insert(END, "🚧 **Toll Information** 🚧\n\n")
            self.result_text.insert(END, f"🚦 Number of Toll Points: {self.route_data['Number_of_Tolls']}\n")

            if self.route_data['Toll_Warning']:
                self.result_text.insert(END, "⚠️ Warning: This route has tolls. Consider alternative routes if needed.\n")

            # Add some spacing for readability
            self.result_text.insert(END, "\n✔️ Route successfully calculated!\n")

            Rout_details = self.route_data
            print("Route Data Dictionary:")
            print(Rout_details)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def set_route(self):
        if not hasattr(self, 'route_data'):
            messagebox.showwarning("Warning", "Please calculate the route first!")
            return

        print("Route Details:\n", self.route_data)

        if self.main_app:
            self.main_app.route_data = self.route_data
            try:
                self.main_app.tabview.set("Driver Details")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to switch tab: {e}")
        else:
            messagebox.showwarning("Warning", "Main App is not connected!")
