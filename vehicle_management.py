import customtkinter as ctk
import firebase_admin
from firebase_admin import credentials, db
from tkinter import messagebox

from admin import MainApp


class AllRoutes(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(corner_radius=15)

        # Firebase Initialization (Optional if already initialized in main)
        try:
            firebase_admin.get_app()
        except ValueError:
            cred = credentials.Certificate("transporteye-dd645-firebase-adminsdk-fbsvc-b04dec4dd0.json")
            firebase_admin.initialize_app(cred, {
                'databaseURL': 'https://transporteye-dd645-default-rtdb.firebaseio.com/'
            })

        # Title
        ctk.CTkLabel(self, text="🚚 Route Details", font=("Arial", 24, "bold")).pack(pady=20)

        # Scrollable Frame (Table Area)
        self.scrollable_frame = ctk.CTkScrollableFrame(self, width=1400, height=450, corner_radius=15)
        self.scrollable_frame.pack(padx=20, pady=10)

        # Table Headers with Row No. added
        headers = ["#", "Vehicle Number", "Vehicle ID", "Driver ID", "Source", "Destination",
                   "Distance (Km)", "Duration", "Estimated Cost (₹)", "Actions"]
        for idx, heading in enumerate(headers):
            ctk.CTkLabel(self.scrollable_frame, text=heading, font=("Arial", 14, "bold"), padx=15).grid(row=0, column=idx, sticky="w", pady=8)

        # Load Data from Firebase
        self.load_route_data()

        # Add Route Button
        add_button = ctk.CTkButton(self, text="Add Route", font=("Arial", 16, "bold"),
                                   fg_color="#1E90FF", hover_color="#0f62b1",text_color="black",
                                   width=200, height=50, corner_radius=15,
                                   command=self.add_route)
        add_button.pack(pady=20)

    def load_route_data(self):
        # Clear previous data if any
        for widget in self.scrollable_frame.winfo_children():
            if isinstance(widget, ctk.CTkLabel) and widget.grid_info()['row'] != 0:
                widget.destroy()

        # Fetch data from Firebase
        route_ref = db.reference("Route")
        profit_loss_ref = db.reference("ProfitAndLoss")
        profit_loss_data = profit_loss_ref.get() or {}
        routes = route_ref.get()

        if routes:
            for row_idx, (route_id, data) in enumerate(routes.items(), start=1):
                vehicle_number = data.get("Vehicle Number", "N/A")
                vehicle_id = data.get("Vehicle ID", "N/A")
                driver_id = data.get("Driver ID", "N/A")
                source = data.get("Source", "N/A")
                destination = data.get("Destination", "N/A")
                distance = data.get("Distance_km", "N/A")
                duration = data.get("Estimated_Duration", "N/A")
                cost = data.get("Estimated_Fuel_Cost_Rs", "N/A")

                # Prepare values with Row Number added as first element
                values = [str(row_idx), vehicle_number, vehicle_id, driver_id, source, destination,
                          f"{distance} Km", duration, f"₹{cost}"]

                # Render each cell in the row
                for col_idx, val in enumerate(values):
                    ctk.CTkLabel(self.scrollable_frame, text=val, font=("Arial", 13), padx=15).grid(row=row_idx, column=col_idx, sticky="w", pady=6)

                # Add "Complete" Button only if Route_ID is not in ProfitAndLoss table
                if route_id not in profit_loss_data:
                    complete_btn = ctk.CTkButton(self.scrollable_frame, text="Complete", font=("Arial", 12, "bold"),
                                                 fg_color="green", hover_color="#009900", width=80, height=30,
                                                 corner_radius=10, command=lambda r_id=route_id: self.complete_route(r_id))
                    complete_btn.grid(row=row_idx, column=len(values), sticky="w", pady=6)
                else:
                    ctk.CTkButton(self.scrollable_frame, text="Completed", font=("Arial", 12, "bold"),
                                  fg_color="grey", width=80, height=30,
                                  corner_radius=10, state="disabled").grid(row=row_idx, column=len(values), sticky="w", pady=6)
        else:
            ctk.CTkLabel(self.scrollable_frame, text="No Route Data Found", font=("Arial", 16)).pack(pady=20)


    def complete_route(self, route_id):
        # Create a popup window
        popup = ctk.CTkToplevel(self)
        popup.geometry("400x320")
        popup.title("Complete Route")
        popup.resizable(False, False)

        # ✅ Ensure Popup Stays on Top & Doesn't Lag
        popup.grab_set()  # Forces popup to be active
        popup.focus_force()  # Brings popup to front

        frame = ctk.CTkFrame(popup)
        frame.pack(padx=20, pady=20, fill="both", expand=True)

        # Title
        ctk.CTkLabel(frame, text="Enter Route Completion Details", font=("Arial", 18, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

        # Route ID
        ctk.CTkLabel(frame, text="Route ID:", font=("Arial", 14)).grid(row=1, column=0, sticky="w", padx=10, pady=5)
        ctk.CTkLabel(frame, text=route_id, font=("Arial", 14, "bold"), text_color="blue").grid(row=1, column=1, sticky="e", padx=10, pady=5)

        # Revenue Input
        ctk.CTkLabel(frame, text="Revenue (₹):", font=("Arial", 14)).grid(row=2, column=0, sticky="w", padx=10, pady=5)
        revenue_entry = ctk.CTkEntry(frame, width=180, border_width=2)
        revenue_entry.grid(row=2, column=1, padx=10, pady=5)

        # Cost Input
        ctk.CTkLabel(frame, text="Cost (₹):", font=("Arial", 14)).grid(row=3, column=0, sticky="w", padx=10, pady=5)
        cost_entry = ctk.CTkEntry(frame, width=180, border_width=2)
        cost_entry.grid(row=3, column=1, padx=10, pady=5)

        # Submit Function
        def submit_details():
            try:
                revenue = float(revenue_entry.get())
                cost = float(cost_entry.get())
                profit = revenue - cost

                # Save profit to Firebase
                profit_loss_ref = db.reference("ProfitAndLoss")
                profit_loss_ref.child(route_id).set({
                    "Route ID": route_id,
                    "Revenue": revenue,
                    "Cost": cost,
                    "Profit": profit
                })

                # Show success message
                messagebox.showinfo("Success", f"✅ Profit: ₹{profit:.2f} recorded for Route ID {route_id}")
                popup.destroy()

                # Refresh the route data table
                self.load_route_data()

            except ValueError:
                messagebox.showerror("❌ Error", "Please enter valid numbers for Revenue and Cost")

        # Submit Button
        submit_button = ctk.CTkButton(frame, text="Submit", font=("Arial", 14, "bold"), fg_color="#0078D7",
                                    hover_color="#005a9e", text_color="white", command=submit_details)
        submit_button.grid(row=4, column=0, columnspan=2, pady=15)

        # Adjust Grid Layout
        frame.columnconfigure(0, weight=1)
        frame.columnconfigure(1, weight=1)

        popup.mainloop()


    def add_route(self):
        app = MainApp()
        app.mainloop()