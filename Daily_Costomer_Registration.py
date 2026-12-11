import customtkinter as ctk
from tkinter import messagebox
import re
import firebase_admin
from firebase_admin import credentials, db, initialize_app, get_app

class CustomerRegistrationForm(ctk.CTkFrame):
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
                    name="customer_registration_app"
                )

        self.customer_ref = db.reference('Customer', app=self.firebase_app)
        self.setup_ui()

    def setup_ui(self):
        ctk.CTkLabel(
            self, 
            text="Customer Registration Form",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="cyan"
        ).pack(pady=20)

        self.scrollable_frame = ctk.CTkScrollableFrame(self, width=750, height=500)
        self.scrollable_frame.pack(pady=20)

        self.name_entry = self.create_row("Full Name:", "Enter full name")
        self.email_entry = self.create_row("Email ID:", "Enter email address")
        self.contact_entry = self.create_row("Contact Number:", "Enter phone number")
        self.address_entry = self.create_row("Address:", "Enter address")
        self.gst_entry = self.create_row("GST Number (Optional):", "Enter GST number")
        self.company_entry = self.create_row("Company Name:", "Enter company name")

        ctk.CTkButton(
            self.scrollable_frame,
            text="Register Customer",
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
        self.contact_entry.configure(border_color="blue")
        self.email_entry.configure(border_color="blue")

        if len(self.contact_entry.get()) != 10 or not self.contact_entry.get().isdigit():
            self.contact_entry.configure(border_color="red")
            errors.append("Mobile number must be exactly 10 digits.")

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

        existing_customers = self.customer_ref.get()
        count = len(existing_customers) if existing_customers else 0
        customer_id = f"Teye_Customer_{count + 1}"

        customer_data = {
            "Full Name": self.name_entry.get(),
            "Email": self.email_entry.get(),
            "Contact": self.contact_entry.get(),
            "Address": self.address_entry.get(),
            "GST Number": self.gst_entry.get(),
            "Company Name": self.company_entry.get()
        }

        self.customer_ref.child(customer_id).set(customer_data)
        self.show_success_message("Customer Registered Successfully!")

if __name__ == "__main__":
    root = ctk.CTk()
    root.geometry("800x600")
    form = CustomerRegistrationForm(root)
    root.mainloop()
