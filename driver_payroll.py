from datetime import datetime
import firebase_admin
from firebase_admin import credentials, db
import customtkinter as ctk
from tkinter import simpledialog, messagebox

class PayrollSystem(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        # Firebase Initialization (only once)
        if not firebase_admin._apps:
            cred = credentials.Certificate("transporteye-dd645-firebase-adminsdk-fbsvc-b04dec4dd0.json")
            firebase_admin.initialize_app(cred, {
                "databaseURL": "https://transporteye-dd645-default-rtdb.firebaseio.com/"
            })

        self.configure(fg_color="#1a1a1a")
        self.build_ui()

    # Build the UI components (tabs and frames)
    def build_ui(self):
        self.tab_view = ctk.CTkTabview(self, width=1050, height=600)
        self.tab_view.pack(pady=20, padx=20, fill="both", expand=True)

        # Add Payroll and Maintenance tabs
        self.tab_view.add("Driver Payroll")
        self.tab_view.add("Vehicle Maintenance")

        # Payroll Tab
        self.payroll_tab = self.tab_view.tab("Driver Payroll")
        self.scrollable_payroll = ctk.CTkScrollableFrame(self.payroll_tab, width=1020, height=550)
        self.scrollable_payroll.pack(pady=10, padx=10, fill="both", expand=True)

        self.refresh_button = ctk.CTkButton(self.payroll_tab, text="Refresh Data", fg_color="#1E90FF", command=self.reload_table)
        self.refresh_button.pack(pady=10)

        # Maintenance Tab
        self.maintenance_tab = self.tab_view.tab("Vehicle Maintenance")
        self.scrollable_maintenance = ctk.CTkScrollableFrame(self.maintenance_tab, width=1020, height=550)
        self.scrollable_maintenance.pack(pady=10, padx=10, fill="both", expand=True)

        self.maintenance_refresh_button = ctk.CTkButton(self.maintenance_tab, text="Refresh Maintenance", fg_color="#1E90FF", command=self.reload_maintenance_table)
        self.maintenance_refresh_button.pack(pady=10)

        # Initial Load
        self.reload_table()
        self.reload_maintenance_table()

    # --- Driver Payroll Section ---
    def fetch_driver_data(self):
        try:
            ref = db.reference("Driver")
            return ref.get()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
            return None

    def reload_table(self):
        self.display_driver_data_in_table()

    def update_salary(self, driver_id):
        new_salary = simpledialog.askstring("Update Salary", f"Enter new salary for {driver_id}:")
        if new_salary:
            try:
                driver_ref = db.reference(f"Driver/{driver_id}")
                driver_ref.update({"Salary": new_salary})
                messagebox.showinfo("Success", f"Salary updated for {driver_id}")
                self.reload_table()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def pay_salary(self, driver_id):
        messagebox.showinfo("Payment", f"Salary Paid to {driver_id}")

    def display_driver_data_in_table(self):
        for widget in self.scrollable_payroll.winfo_children():
            widget.destroy()

        data = self.fetch_driver_data()
        if data:
            header_row = ctk.CTkFrame(self.scrollable_payroll, fg_color="#333333")
            header_row.pack(fill="x", pady=5)

            headers = ["Driver ID", "Name", "Salary", "License Expiry", "Contact", "Vehicle Type", "Update", "Pay"]
            for header in headers:
                ctk.CTkLabel(header_row, text=header, font=("Arial", 14, "bold"),
                             width=110, anchor="center", fg_color="#444444", corner_radius=5).pack(side="left", padx=2, pady=2)

            for driver_id, driver_info in data.items():
                row = ctk.CTkFrame(self.scrollable_payroll, fg_color="#222222")
                row.pack(fill="x", pady=2)

                columns = [
                    driver_id,
                    driver_info.get("Full Name", "Unknown"),
                    driver_info.get("Salary", "N/A"),
                    driver_info.get("License Expiry", "N/A"),
                    driver_info.get("Contact", "Unknown"),
                    driver_info.get("Vehicle Type", "Unknown"),
                ]

                for col in columns:
                    ctk.CTkLabel(row, text=col, font=("Arial", 12), width=110,
                                 anchor="center", fg_color="#333333", corner_radius=5).pack(side="left", padx=2, pady=2)

                ctk.CTkButton(row, text="Update", width=90, fg_color="#FFB700", text_color="black",
                              command=lambda d_id=driver_id: self.update_salary(d_id)).pack(side="left", padx=5, pady=2)

                ctk.CTkButton(row, text="Pay", width=90, fg_color="#00C851", text_color="white",
                              command=lambda d_id=driver_id: self.pay_salary(d_id)).pack(side="left", padx=5, pady=2)
        else:
            ctk.CTkLabel(self.scrollable_payroll, text="No driver data available", font=("Arial", 14)).pack(pady=5, padx=5)

    # --- Vehicle Maintenance Section ---
    def fetch_vehicle_data(self):
        try:
            ref = db.reference("Vehicle")
            return ref.get()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))
            return None

    def reload_maintenance_table(self):
        self.display_vehicle_maintenance_table()

    def update_maintenance_cost(self, vehicle_id):
        new_cost = simpledialog.askstring("Update Maintenance Cost", f"Enter new maintenance cost for {vehicle_id}:")
        if new_cost:
            try:
                vehicle_ref = db.reference(f"Vehicle/{vehicle_id}")
                vehicle_ref.update({"Maintenance Cost": new_cost})
                messagebox.showinfo("Success", f"Maintenance cost updated for {vehicle_id}")
                self.reload_maintenance_table()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def mark_serviced(self, vehicle_id):
        current_date = datetime.now().strftime("%Y-%m-%d")  
        try:
            vehicle_ref = db.reference(f"Vehicle/{vehicle_id}")
            vehicle_ref.update({"Last Service Date": current_date})
            messagebox.showinfo("Serviced", f"Vehicle {vehicle_id} marked as serviced! Last Service Date updated to {current_date}")
            self.reload_maintenance_table()
        except Exception as e:
            messagebox.showerror("Error", str(e))


    def display_vehicle_maintenance_table(self):
        for widget in self.scrollable_maintenance.winfo_children():
            widget.destroy()

        data = self.fetch_vehicle_data()
        if data:
            header_row = ctk.CTkFrame(self.scrollable_maintenance, fg_color="#333333")
            header_row.pack(fill="x", pady=5)

            headers = ["Vehicle ID", "Model", "Maintenance Cost", "Last Service", "Status", "Update Cost", "Serviced"]
            for header in headers:
                ctk.CTkLabel(header_row, text=header, font=("Arial", 14, "bold"),
                             width=110, anchor="center", fg_color="#444444", corner_radius=5).pack(side="left", padx=2, pady=2)

            for vehicle_id, vehicle_info in data.items():
                row = ctk.CTkFrame(self.scrollable_maintenance, fg_color="#222222")
                row.pack(fill="x", pady=2)

                columns = [
                    vehicle_id,
                    vehicle_info.get("Model", "Unknown"),
                    vehicle_info.get("Maintenance Cost", "N/A"),
                    vehicle_info.get("Last Service Date", "N/A"),
                    vehicle_info.get("Status", "Unknown"),
                ]

                for col in columns:
                    ctk.CTkLabel(row, text=col, font=("Arial", 12), width=110,
                                 anchor="center", fg_color="#333333", corner_radius=5).pack(side="left", padx=2, pady=2)

                ctk.CTkButton(row, text="Update Cost", width=90, fg_color="#FFB700", text_color="black",
                              command=lambda v_id=vehicle_id: self.update_maintenance_cost(v_id)).pack(side="left", padx=5, pady=2)

                ctk.CTkButton(row, text="Serviced", width=90, fg_color="#00C851", text_color="white",
                              command=lambda v_id=vehicle_id: self.mark_serviced(v_id)).pack(side="left", padx=5, pady=2)
        else:
            ctk.CTkLabel(self.scrollable_maintenance, text="No vehicle data available", font=("Arial", 14)).pack(pady=5, padx=5)
