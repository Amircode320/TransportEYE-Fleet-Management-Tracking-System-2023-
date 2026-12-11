from tkinter import messagebox, END
import firebase_admin
from firebase_admin import credentials, db
import customtkinter as ctk

# Firebase Initialization
if not firebase_admin._apps:
    cred = credentials.Certificate("transporteye-dd645-firebase-adminsdk-fbsvc-b04dec4dd0.json")
    firebase_admin.initialize_app(cred, {
        'databaseURL': 'https://transporteye-dd645-default-rtdb.firebaseio.com/'
    })

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class DriverApp(ctk.CTkFrame):
    def __init__(self, master=None, main_app=None):
        super().__init__(master, width=600, height=800)
        self.pack_propagate(False)
        self.main_app = main_app

        # Scrollable Area
        scroll_frame = ctk.CTkScrollableFrame(self, width=580, height=780)
        scroll_frame.pack(pady=10, padx=10, fill="both", expand=True)

        ctk.CTkLabel(scroll_frame, text="Driver Details Page", font=("Arial", 26, "bold")).pack(pady=20)

        # ================== DRIVER ID SEARCH SECTION ==================
        driver_id_frame = ctk.CTkFrame(scroll_frame)
        driver_id_frame.pack(pady=10, padx=20, fill="x")

        ctk.CTkLabel(driver_id_frame, text="Search Driver ID:", font=("Arial", 15)).grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.driver_id_entry = ctk.CTkEntry(driver_id_frame, width=350, font=("Arial", 15))
        self.driver_id_entry.grid(row=0, column=1, padx=10, pady=5, sticky="we")
        self.driver_id_entry.bind('<KeyRelease>', self.show_suggestions)

        # Suggestion Styled Box
        self.suggestion_frame = ctk.CTkFrame(scroll_frame, fg_color="#1a1a1a", corner_radius=10)
        self.suggestion_frame.pack(padx=20, fill="x")
        self.suggestion_list = ctk.CTkTextbox(self.suggestion_frame, width=500, height=100, font=("Arial", 14), wrap="none")
        self.suggestion_list.pack(padx=10, pady=5, fill="x")
        self.suggestion_list.bind("<Button-1>", self.fill_from_suggestion)
        self.suggestion_list.configure(state="disabled")

        # ================== DRIVER DETAIL FORM ==================
        form_frame = ctk.CTkFrame(scroll_frame)
        form_frame.pack(pady=20, padx=20, fill="x")

        self.driver_fields = {}
        self.fields = [
            "Aadhaar", "Address", "Contact", "DOB", "Email",
            "Emergency Contact Name", "Emergency Contact Number",
            "Experience", "Full Name", "License Expiry", "License Number",
            "Medical Fitness", "Police Verification", "Vehicle Type", "Vision Test"
        ]

        for idx, field in enumerate(self.fields):
            self.add_form_row(form_frame, field, idx)

        # ================== COLLECT DATA BUTTON ==================
        get_data_button = ctk.CTkButton(scroll_frame, text="Next", command=self.collect_data, hover_color="#2d9cdb")
        get_data_button.pack(pady=20)

        self.Driver_data = {}

    def add_form_row(self, frame, field, row):
        ctk.CTkLabel(frame, text=f"{field}:", font=("Arial", 14)).grid(row=row, column=0, padx=10, pady=8, sticky="w")
        entry = ctk.CTkEntry(frame, width=350, font=("Arial", 14))
        entry.grid(row=row, column=1, padx=10, pady=8, sticky="we")
        self.driver_fields[field] = entry

    def show_suggestions(self, event):
        self.suggestion_list.configure(state="normal")
        self.suggestion_list.delete("1.0", END)
        query = self.driver_id_entry.get()
        drivers = db.reference('Driver').get()
        if drivers and query:
            for driver_id in drivers:
                if query.lower() in driver_id.lower():
                    self.suggestion_list.insert(END, f"{driver_id}\n")
        self.suggestion_list.configure(state="disabled")

    def fill_from_suggestion(self, event):
        try:
            cursor_pos = self.suggestion_list.index("@%s,%s" % (event.x, event.y))
            line_text = self.suggestion_list.get(f"{cursor_pos} linestart", f"{cursor_pos} lineend").strip()
            if line_text:
                self.driver_id_entry.delete(0, END)
                self.driver_id_entry.insert(0, line_text)
                self.suggestion_list.configure(state="normal")
                self.suggestion_list.delete("1.0", END)
                self.suggestion_list.configure(state="disabled")
                self.load_driver_data(line_text)
        except Exception as e:
            print("Selection Error:", e)

    def load_driver_data(self, driver_id):
        data = db.reference(f'Driver/{driver_id}').get()
        if data:
            for field, entry in self.driver_fields.items():
                entry.delete(0, END)
                entry.insert(0, data.get(field, ""))
        else:
            messagebox.showerror("Error", "Driver not found!")

    def collect_data(self):
        self.Driver_data = {
            "Driver ID": self.driver_id_entry.get(),
            **{field: entry.get() for field, entry in self.driver_fields.items()}
        }
        print("Driver Data Dictionary:\n", self.Driver_data)

        if self.main_app:
            self.main_app.driver_data = self.Driver_data
            self.main_app.tabview.set("Vehicle Details")
        else:
            messagebox.showwarning("Warning", "Main App is not connected!")


# Example usage
if __name__ == "__main__":
    app = ctk.CTk()
    app.geometry("600x600")
    app.title("Driver Details")
    driver_app = DriverApp(master=app)
    driver_app.pack(fill="both", expand=True)
    app.mainloop()
