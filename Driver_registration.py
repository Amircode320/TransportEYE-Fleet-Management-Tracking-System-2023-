import customtkinter as ctk
from tkinter import messagebox
import re
import firebase_admin
from firebase_admin import credentials, db, initialize_app, get_app

from Mail import send_welcome_email

class DriverRegistrationForm(ctk.CTkFrame):
    def __init__(self, parent, firebase_app=None):
        super().__init__(parent)
        self.pack(fill="both", expand=True)
        # Global appearance mode can be set once. It’s fine to call it here as well.
        ctk.set_appearance_mode("dark")
        
        # Use the provided firebase_app; if not provided, then try to get the default.
        if firebase_app is not None:
            self.firebase_app = firebase_app
        else:
            try:
                self.firebase_app = get_app()
            except ValueError:
                # If no Firebase app exists, initialize one using a unique name.
                cred = credentials.Certificate("transporteye-dd645-firebase-adminsdk-fbsvc-b04dec4dd0.json")
                self.firebase_app = initialize_app(
                    cred,
                    {
                        'databaseURL': "https://transporteye-dd645-default-rtdb.firebaseio.com/"
                    },
                    name="driver_registration_app"
                )
        
        # Get a reference to the 'Driver' node in the database using the given Firebase app.
        self.driver_ref = db.reference('Driver', app=self.firebase_app)
        
        self.setup_ui()

    def setup_ui(self):
        ctk.CTkLabel(
            self, 
            text="Driver Registration Form",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="cyan"
        ).pack(pady=20)

        # Create a scrollable frame for the form contents
        self.scrollable_frame = ctk.CTkScrollableFrame(self, width=750, height=500)
        self.scrollable_frame.pack(pady=20)

        # Form Fields
        self.name_entry = self.create_row("Full Name:", "Enter full name")
        self.email_entry = self.create_row("Email ID:", "Enter email address")
        self.dob_entry = self.create_row("Date of Birth:", "DD/MM/YYYY")
        self.contact_entry = self.create_row("Contact Number:", "Enter phone number")
        self.address_entry = self.create_row("Residential Address:", "Enter address")
        self.aadhaar_entry = self.create_row("Aadhaar Card Number:", "Enter Aadhaar number")
        self.license_entry = self.create_row("Driving License Number:", "Enter license number")
        self.license_expiry_entry = self.create_row("License Expiry Date:", "DD/MM/YYYY")
        self.experience_entry = self.create_row("Driving Experience:", "Years of experience")
        self.vehicle_type_entry = self.create_row("Vehicle Type Expertise:", "Light/Heavy/Commercial")

        # Dropdown Fields
        self.police_verification_var = ctk.StringVar(value="Yes")
        self.create_dropdown_row("Police Verification:", self.police_verification_var, ["Yes", "No"])
        self.medical_fitness_var = ctk.StringVar(value="Yes")
        self.create_dropdown_row("Medical Fitness Certificate:", self.medical_fitness_var, ["Yes", "No"])
        self.vision_test_var = ctk.StringVar(value="Yes")
        self.create_dropdown_row("Vision Test Passed:", self.vision_test_var, ["Yes", "No"])

        self.emergency_name_entry = self.create_row("Emergency Contact Name:", "Enter contact name")
        self.emergency_number_entry = self.create_row("Emergency Contact Number:", "Enter contact number")

        # Button to save the driver registration data
        ctk.CTkButton(
            self.scrollable_frame,
            text="Register Driver",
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

    def create_dropdown_row(self, label_text, variable, dropdown_values):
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
        dropdown = ctk.CTkOptionMenu(
            row_frame,
            values=dropdown_values,
            variable=variable,
            width=300
        )
        dropdown.pack(side="right", padx=5)

    def validate_data(self):
        errors = []
        # Reset border colors for validators
        for entry in [self.contact_entry, self.aadhaar_entry, self.license_entry, self.email_entry]:
            entry.configure(border_color="blue")

        if len(self.contact_entry.get()) != 10 or not self.contact_entry.get().isdigit():
            self.contact_entry.configure(border_color="red")
            errors.append("Mobile number must be exactly 10 digits.")

        if len(self.aadhaar_entry.get()) != 12 or not self.aadhaar_entry.get().isdigit():
            self.aadhaar_entry.configure(border_color="red")
            errors.append("Aadhaar number must be exactly 12 digits.")

        if len(self.license_entry.get()) < 6 or not self.license_entry.get().isalnum():
            self.license_entry.configure(border_color="red")
            errors.append("License must be alphanumeric and at least 6 characters.")

        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, self.email_entry.get()):
            self.email_entry.configure(border_color="red")
            errors.append("Invalid email format.")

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
                # Animate the text color (optional)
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

        existing_drivers = self.driver_ref.get()
        count = len(existing_drivers) if existing_drivers else 0
        driver_id = f"Teye_Driver_{count + 1}"

        driver_data = {
            "Full Name": self.name_entry.get(),
            "Email": self.email_entry.get(),
            "DOB": self.dob_entry.get(),
            "Contact": self.contact_entry.get(),
            "Address": self.address_entry.get(),
            "Aadhaar": self.aadhaar_entry.get(),
            "License Number": self.license_entry.get(),
            "License Expiry": self.license_expiry_entry.get(),
            "Experience": self.experience_entry.get(),
            "Vehicle Type": self.vehicle_type_entry.get(),
            "Police Verification": self.police_verification_var.get(),
            "Medical Fitness": self.medical_fitness_var.get(),
            "Vision Test": self.vision_test_var.get(),
            "Emergency Contact Name": self.emergency_name_entry.get(),
            "Emergency Contact Number": self.emergency_number_entry.get()
        }

        self.driver_ref.child(driver_id).set(driver_data)
        self.show_success_message("Driver Registered Successfully!")

        # ✅ Send Welcome Email after successful registration
        send_welcome_email(driver_data, driver_id)


if __name__ == "__main__":
    # For standalone testing, create a CTk window and invoke the form.
    root = ctk.CTk()
    root.geometry("800x600")
    form = DriverRegistrationForm(root)
    root.mainloop()