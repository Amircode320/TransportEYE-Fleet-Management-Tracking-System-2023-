import customtkinter as ctk
from tkinter import messagebox
import re
import firebase_admin
from firebase_admin import credentials, db, initialize_app, get_app

class VehicleRegistrationForm(ctk.CTkFrame):
    def __init__(self, parent, firebase_app=None):
        super().__init__(parent)
        self.pack(fill="both", expand=True)
        ctk.set_appearance_mode("dark")

        if firebase_app is not None:
            self.firebase_app = firebase_app
        else:
            try:
                self.firebase_app = get_app()
            except ValueError:
                cred = credentials.Certificate("transporteye-dd645-firebase-adminsdk-fbsvc-b04dec4dd0.json")
                self.firebase_app = initialize_app(
                    cred,
                    {'databaseURL': "https://transporteye-dd645-default-rtdb.firebaseio.com/"},
                    name="vehicle_registration_app"
                )

        self.vehicle_ref = db.reference('Vehicle', app=self.firebase_app)
        self.setup_ui()

    def setup_ui(self):
        ctk.CTkLabel(
            self, 
            text="Vehicle Registration Form",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="cyan"
        ).pack(pady=20)

        self.scrollable_frame = ctk.CTkScrollableFrame(self, width=750, height=500)
        self.scrollable_frame.pack(pady=20)

        # Form Fields
        self.vehicle_number_entry = self.create_row("Vehicle Number:", "Enter vehicle number")
        self.vehicle_type_entry = self.create_row("Vehicle Type:", "Truck / Bus / Van / Other")
        self.model_entry = self.create_row("Model:", "Enter model")
        self.manufacture_year_entry = self.create_row("Manufacture Year:", "YYYY")
        self.chassis_number_entry = self.create_row("Chassis Number:", "Enter chassis number")
        self.engine_number_entry = self.create_row("Engine Number:", "Enter engine number")
        self.fuel_type_entry = self.create_row("Fuel Type:", "Diesel / Petrol / Electric / CNG")
        self.registration_date_entry = self.create_row("Registration Date:", "DD/MM/YYYY")
        self.insurance_number_entry = self.create_row("Insurance Policy Number:", "Enter insurance number")
        self.insurance_expiry_entry = self.create_row("Insurance Expiry Date:", "DD/MM/YYYY")
        self.fitness_expiry_entry = self.create_row("Fitness Certificate Expiry:", "DD/MM/YYYY")
        self.permit_number_entry = self.create_row("Permit Number:", "Enter permit number")
        self.permit_expiry_entry = self.create_row("Permit Expiry Date:", "DD/MM/YYYY")
        self.capacity_entry = self.create_row("Load/Passenger Capacity:", "Enter capacity")

        # Button to save the vehicle data
        ctk.CTkButton(
            self.scrollable_frame,
            text="Register Vehicle",
            command=self.save_to_firebase,
            fg_color="green",
            corner_radius=10,
            width=200
        ).pack(pady=30)

    def create_row(self, label_text, placeholder_text):
        row_frame = ctk.CTkFrame(self.scrollable_frame)
        row_frame.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(
            row_frame,
            text=label_text,
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="white",
            anchor="w",
            width=250
        ).pack(side="left", padx=5)
        entry = ctk.CTkEntry(
            row_frame,
            width=300,
            placeholder_text=placeholder_text,
            border_color="blue",
            corner_radius=10
        )
        entry.pack(side="right", padx=5)
        return entry

    def validate_data(self):
        errors = []
        # Reset borders for validation
        for entry in [self.vehicle_number_entry, self.chassis_number_entry, self.engine_number_entry]:
            entry.configure(border_color="blue")

        if not re.match(r'^[A-Z]{2}\d{2}[A-Z]{2}\d{4}$', self.vehicle_number_entry.get()):
            self.vehicle_number_entry.configure(border_color="red")
            errors.append("Vehicle number format invalid. Example: MH12AB1234")

        if len(self.chassis_number_entry.get()) < 6:
            self.chassis_number_entry.configure(border_color="red")
            errors.append("Chassis number must be at least 6 characters.")

        if len(self.engine_number_entry.get()) < 6:
            self.engine_number_entry.configure(border_color="red")
            errors.append("Engine number must be at least 6 characters.")

        return errors

    def show_success_message(self, message):
        success_label = ctk.CTkLabel(
            self,
            text=message,
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="green"
        )
        success_label.place(relx=0.5, rely=0.95, anchor="center")

        def animate(opacity=0):
            if opacity <= 1:
                success_label.configure(text_color=("green", f"#00FF000{int(opacity * 255):02x}"))
                self.after(50, lambda: animate(opacity + 0.05))
            else:
                self.after(3000, success_label.destroy)
        animate()

    def save_to_firebase(self):
        errors = self.validate_data()
        if errors:
            messagebox.showerror("Validation Error", "\n".join(errors))
            return

        existing_vehicles = self.vehicle_ref.get()
        count = len(existing_vehicles) if existing_vehicles else 0
        vehicle_id = f"Teye_Vehicle_{count + 1}"

        vehicle_data = {
            "Vehicle Number": self.vehicle_number_entry.get(),
            "Vehicle Type": self.vehicle_type_entry.get(),
            "Model": self.model_entry.get(),
            "Manufacture Year": self.manufacture_year_entry.get(),
            "Chassis Number": self.chassis_number_entry.get(),
            "Engine Number": self.engine_number_entry.get(),
            "Fuel Type": self.fuel_type_entry.get(),
            "Registration Date": self.registration_date_entry.get(),
            "Insurance Number": self.insurance_number_entry.get(),
            "Insurance Expiry": self.insurance_expiry_entry.get(),
            "Fitness Expiry": self.fitness_expiry_entry.get(),
            "Permit Number": self.permit_number_entry.get(),
            "Permit Expiry": self.permit_expiry_entry.get(),
            "Capacity": self.capacity_entry.get()
        }

        self.vehicle_ref.child(vehicle_id).set(vehicle_data)
        self.show_success_message("Vehicle Registered Successfully!")

if __name__ == "__main__":
    root = ctk.CTk()
    root.geometry("800x600")
    form = VehicleRegistrationForm(root)
    root.mainloop()
