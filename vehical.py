from datetime import datetime
from tkinter import messagebox, END
import firebase_admin
from firebase_admin import credentials, db
import customtkinter as ctk

# Initialize Firebase (Make sure to initialize it once)
if not firebase_admin._apps:
    cred = credentials.Certificate("transporteye-dd645-firebase-adminsdk-fbsvc-b04dec4dd0.json")
    firebase_admin.initialize_app(cred, {
        'databaseURL': 'https://transporteye-dd645-default-rtdb.firebaseio.com/'
    })

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
Vehical_details = {}

class VehicleApp(ctk.CTkFrame):
    def __init__(self, master=None, main_app=None):
        super().__init__(master, width=600, height=750)
        self.pack_propagate(False)
        self.main_app = main_app  # Store reference if needed

        ctk.CTkLabel(self, text="Vehicle Details Page", font=("Arial", 24)).pack(pady=20)

        # Vehicle ID & Suggestion Section
        vehicle_id_frame = ctk.CTkFrame(self)
        vehicle_id_frame.pack(pady=10, padx=10, fill="x")

        ctk.CTkLabel(vehicle_id_frame, text="Vehicle ID:", font=("Arial", 15)).grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.vehicle_id_entry = ctk.CTkEntry(vehicle_id_frame, width=300, font=("Arial", 15))
        self.vehicle_id_entry.grid(row=0, column=1, padx=10, pady=5, sticky="we")
        self.vehicle_id_entry.bind('<KeyRelease>', self.show_vehicle_suggestions)

        # Black Canvas for suggestions
        self.suggestion_canvas = ctk.CTkCanvas(self, width=580, height=100, bg="#1a1a1a", highlightthickness=0)
        self.suggestion_canvas.pack(padx=10, pady=5, fill="x")

        # Vehicle Details Section
        self.vehicle_fields = {}
        vehicle_details_frame = ctk.CTkScrollableFrame(self, width=580, height=350)
        vehicle_details_frame.pack(padx=10, pady=10, fill="both", expand=True)

        fields = [
            "Capacity", "Chassis Number", "Engine Number", "Fitness Expiry", "Fuel Type",
            "Insurance Expiry", "Insurance Number", "Manufacture Year", "Model",
            "Permit Expiry", "Permit Number", "Registration Date", "Vehicle Number", "Vehicle Type"
        ]

        for idx, field in enumerate(fields):
            self.add_form_row(vehicle_details_frame, field, idx)

        # Buttons Section
        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack(pady=20)

        
        ctk.CTkButton(btn_frame, text="Set Route",text_color="black", command=self.print_vehicle_data).grid(row=0, column=2, padx=10)

    # Method to create entry row
    def add_form_row(self, frame, field, row):
        ctk.CTkLabel(frame, text=f"{field}:", font=("Arial", 13)).grid(row=row, column=0, padx=10, pady=5, sticky="w")
        entry = ctk.CTkEntry(frame, width=300, font=("Arial", 13))
        entry.grid(row=row, column=1, padx=10, pady=5, sticky="we")
        self.vehicle_fields[field] = entry

    # Suggestion while typing vehicle ID
    def show_vehicle_suggestions(self, event):
        self.suggestion_canvas.delete("all")  # Clear previous suggestions
        query = self.vehicle_id_entry.get()
        vehicles = db.reference('Vehicle').get()
        y_pos = 10
        if vehicles:
            for vehicle_id in vehicles:
                if query.lower() in vehicle_id.lower():
                    self.suggestion_canvas.create_text(10, y_pos, anchor='nw', fill="white", font=("Arial", 12),
                                                       text=vehicle_id, tags=vehicle_id)
                    y_pos += 20

            # Bind click event for selecting from canvas
            self.suggestion_canvas.tag_bind("all", "<Button-1>", self.fill_from_vehicle_suggestion)

    # Fill form when suggestion selected
    def fill_from_vehicle_suggestion(self, event):
        x, y = event.x, event.y
        clicked_items = self.suggestion_canvas.find_overlapping(x, y, x+1, y+1)
        if clicked_items:
            vehicle_id = self.suggestion_canvas.itemcget(clicked_items[0], 'text')
            self.vehicle_id_entry.delete(0, END)
            self.vehicle_id_entry.insert(0, vehicle_id)
            self.suggestion_canvas.delete("all")
            self.fetch_vehicle_data(vehicle_id)

    # Load data into form
    def load_vehicle_data(self):
        vehicle_id = self.vehicle_id_entry.get().strip()
        if not vehicle_id:
            messagebox.showerror("Error", "Please enter a Vehicle ID")
            return
        self.fetch_vehicle_data(vehicle_id)

    # Fetch data from Firebase
    def fetch_vehicle_data(self, vehicle_id):
        data = db.reference(f'Vehicle/{vehicle_id}').get()
        if data:
            for field, entry in self.vehicle_fields.items():
                entry.delete(0, END)
                entry.insert(0, data.get(field, ""))
        else:
            messagebox.showerror("Error", "Vehicle not found!")

    # Store data to Firebase
    def store_vehicle_data(self):
        vehicle_id = self.vehicle_id_entry.get().strip()
        if not vehicle_id:
            messagebox.showerror("Error", "Please enter a Vehicle ID")
            return

        vehicle_data = {field: entry.get().strip() for field, entry in self.vehicle_fields.items()}
        db.reference(f'Vehicle/{vehicle_id}').set(vehicle_data)

    # ✅ Get all form data in a dictionary
    def get_vehicle_data(self):
        vehicle_data = {}
        for field, entry in self.vehicle_fields.items():
            vehicle_data[field] = entry.get().strip()
            vehicle_data["Vehicle ID"] = self.vehicle_id_entry.get().strip()
        return vehicle_data

    def print_vehicle_data(self):
        Vehical_details = self.get_vehicle_data()
        print("Vehicle Data Dictionary:\n", Vehical_details)

        # Save vehicle data to main app
        if self.main_app:
            self.main_app.vehicle_data = Vehical_details

            # 🔥 Check if any required data is missing
            if not self.main_app.route_data:
                messagebox.showerror("Error", "Route data is missing! Cannot save to Firebase.")
                return
            if not self.main_app.driver_data:
                messagebox.showerror("Error", "Driver data is missing! Cannot save to Firebase.")
                return
            if not self.main_app.vehicle_data:
                messagebox.showerror("Error", "Vehicle data is missing! Cannot save to Firebase.")
                return

            # 🔥 Merge everything with Vehicle ID and current time added
            final_data = {
                **self.main_app.route_data,      # Merging Route_Details
                **self.main_app.driver_data,     # Merging Driver_Details
                **self.main_app.vehicle_data     # Merging Vehicle_Details
            }

            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            final_data['Timestamp'] = current_time

            print("\n✅ Final Merged Data with Vehicle ID and Timestamp:\n", final_data)

            try:
                route_id = self.main_app.route_data.get('Route_ID', f"Route_{int(datetime.now().timestamp())}")
                db.reference(f'Route/{route_id}').set(final_data)

                print(f"\n✅ Final Data successfully stored in Firebase under Route/{route_id}")
                messagebox.showinfo("Success", f"Data saved successfully in Firebase\nRoute ID: {route_id}")

            except Exception as e:
                messagebox.showerror("Firebase Error", f"Failed to store data in Firebase:\n{str(e)}")

        else:
            messagebox.showwarning("Warning", "Main App is not connected!")

