import customtkinter as ctk
import firebase_admin
from firebase_admin import credentials, db
import webbrowser

# 🔹 Firebase Initialization
cred_obj = credentials.Certificate("transporteye-dd645-firebase-adminsdk-fbsvc-b04dec4dd0.json")
firebase_admin.initialize_app(cred_obj, {
    'databaseURL': 'https://transporteye-dd645-default-rtdb.firebaseio.com/'
})

def fetch_vehicle_ids():
    ref = db.reference("/devices")
    data = ref.get()
    return list(data.keys()) if data else []

class EmergencySystem(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.vehicle_ids = fetch_vehicle_ids()
        self.grid(sticky="nsew")
        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure((0, 1, 2), weight=1)

        # Heading
        heading = ctk.CTkLabel(self, text="Emergency Management System", font=("Arial", 30, "bold"))
        heading.grid(row=0, column=0, columnspan=2, pady=10, sticky="n")

        # Hospital Section
        self.create_hospital_section()
        
        # Police Section
        self.create_police_section()
        
        # Product Management
        self.create_product_section()
        
        # Vehicle Maintenance
        self.create_maintenance_section()

    def create_vehicle_dropdown(self, parent_frame):
        frame = ctk.CTkFrame(parent_frame)
        ctk.CTkLabel(frame, text="Select Vehicle:").pack(side="left", padx=5)
        combo = ctk.CTkComboBox(frame, values=self.vehicle_ids, width=200)
        combo.pack(side="left", padx=5)
        frame.pack(pady=5)
        return combo

    def create_hospital_section(self):
        frame = ctk.CTkFrame(self, corner_radius=10)
        frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(frame, text="🏥 Hospital Services", font=("Arial", 16, "bold")).pack(pady=5)
        self.hospital_combo = self.create_vehicle_dropdown(frame)
        
        buttons = [
            ("Find Nearest Hospital", "green", self.find_nearest_hospital),
            ("Call Ambulance", "#228B22", lambda: self.emergency_action("Ambulance")),
            ("First Aid Guide", "#32CD32", lambda: self.emergency_action("First Aid"))
        ]
        for text, color, cmd in buttons:
            ctk.CTkButton(frame, text=text, command=cmd, fg_color=color, width=200).pack(pady=5)

    def create_police_section(self):
        frame = ctk.CTkFrame(self, corner_radius=10)
        frame.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(frame, text="🚔 Legal Help", font=("Arial", 16, "bold")).pack(pady=5)
        self.police_combo = self.create_vehicle_dropdown(frame)
        
        buttons = [
            ("Find Nearest Police Station", "#1E90FF", self.find_nearest_police_station),
            ("Emergency Helpline", "#4682B4", lambda: self.emergency_action("Helpline")),
            ("Report Accident", "#6495ED", lambda: self.emergency_action("Accident Report"))
        ]
        for text, color, cmd in buttons:
            ctk.CTkButton(frame, text=text, command=cmd, fg_color=color, width=200).pack(pady=5)

    def get_vehicle_location(self, vehicle_id):
        if not vehicle_id:
            print("⚠️ Please select a vehicle ID!")
            return None, None
        
        ref = db.reference(f"/devices/{vehicle_id}/location_data")
        location_data = ref.order_by_key().limit_to_last(1).get()
        
        if location_data:
            latest_entry = list(location_data.values())[0]
            return latest_entry.get("latitude"), latest_entry.get("longitude")
        return None, None

    def find_nearest_hospital(self):
        vehicle_id = self.hospital_combo.get()
        lat, lng = self.get_vehicle_location(vehicle_id)
        if lat and lng:
            webbrowser.open(f"https://www.google.com/maps/search/hospital/@{lat},{lng},15z")
            print("✅ Hospital search initiated!")

    def find_nearest_police_station(self):
        vehicle_id = self.police_combo.get()
        lat, lng = self.get_vehicle_location(vehicle_id)
        if lat and lng:
            webbrowser.open(f"https://www.google.com/maps/search/police+station/@{lat},{lng},15z")
            print("✅ Police station search initiated!")

    def create_product_section(self):
        frame = ctk.CTkFrame(self, corner_radius=10)
        frame.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(frame, text="📦 Product Management", font=("Arial", 16, "bold")).pack(pady=5)
        self.product_combo = self.create_vehicle_dropdown(frame)
        
        buttons = [
            ("Secure Goods", "#FFA500", lambda: self.emergency_action("Secure Goods")),
            ("Damage Report", "#FF7F50", lambda: self.emergency_action("Damage Report")),
            ("Alternative Transport", "#FF8C00", lambda: self.emergency_action("Alternative Transport"))
        ]
        for text, color, cmd in buttons:
            ctk.CTkButton(frame, text=text, command=cmd, fg_color=color, width=200).pack(pady=5)

    def create_maintenance_section(self):
        frame = ctk.CTkFrame(self, corner_radius=10)
        frame.grid(row=2, column=1, padx=10, pady=10, sticky="nsew")
        
        ctk.CTkLabel(frame, text="🚗 Vehicle Maintenance", font=("Arial", 16, "bold")).pack(pady=5)
        self.maintenance_combo = self.create_vehicle_dropdown(frame)
        
        buttons = [
            ("Find Mechanic", "#778899", self.find_mechanic),
            ("Call Towing", "#6B8E23", lambda: self.emergency_action("Towing")),
            ("Fix Tire", "#808080", lambda: self.emergency_action("Tire Fix"))
        ]
        for text, color, cmd in buttons:
            ctk.CTkButton(frame, text=text, command=cmd, fg_color=color, width=200).pack(pady=5)

    def find_mechanic(self):
        vehicle_id = self.maintenance_combo.get()
        lat, lng = self.get_vehicle_location(vehicle_id)
        if lat and lng:
            webbrowser.open(f"https://www.google.com/maps/search/auto+repair/@{lat},{lng},15z")
            print("✅ Mechanic search initiated!")

    @staticmethod
    def emergency_action(service):
        print(f"{service} action triggered!")

if __name__ == "__main__":
    app = ctk.CTk()
    app.title("Emergency Management System")
    app.geometry("900x700")
    EmergencySystem(app).grid(row=0, column=0, sticky="nsew")
    app.mainloop()