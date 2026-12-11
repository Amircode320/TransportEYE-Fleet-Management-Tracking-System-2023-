import customtkinter as ctk
import tkinter as tk

# Expanded list of 20 Emergency Alerts with additional driver and vehicle details.
alerts = [
    {
        "title": "Accident Alert",
        "description": "Vehicle #1234 has met with an accident at Highway 50 near City Center.",
        "time": "12:34 PM",
        "vehicle_no": "1234",
        "driver_id": "D001",
        "driver_name": "Rahul Sharma",
        "mobile": "+91 9876543210"
    },
    {
        "title": "Fuel Alert",
        "description": "Vehicle #2345 is running low on fuel. Please arrange for refueling at the earliest.",
        "time": "12:45 PM",
        "vehicle_no": "2345",
        "driver_id": "D002",
        "driver_name": "Suman Devi",
        "mobile": "+91 9123456780"
    },
    {
        "title": "Tyre Puncture",
        "description": "Vehicle #3456 has a tyre puncture reported near Riverside Road.",
        "time": "1:05 PM",
        "vehicle_no": "3456",
        "driver_id": "D003",
        "driver_name": "Vikram Singh",
        "mobile": "+91 9988776655"
    },
    {
        "title": "Maintenance Required",
        "description": "Vehicle #4567 requires servicing. Schedule maintenance to avoid further issues.",
        "time": "1:10 PM",
        "vehicle_no": "4567",
        "driver_id": "D004",
        "driver_name": "Preeti Gupta",
        "mobile": "+91 9876501234"
    },
    {
        "title": "Delay Alert",
        "description": "Vehicle #5678 is experiencing significant delays due to heavy traffic. Delivery may be late.",
        "time": "1:30 PM",
        "vehicle_no": "5678",
        "driver_id": "D005",
        "driver_name": "Amit Kumar",
        "mobile": "+91 9765432109"
    },
    {
        "title": "Other Emergency",
        "description": "Vehicle #6789 reported an unforeseen malfunction. Please review the report.",
        "time": "1:45 PM",
        "vehicle_no": "6789",
        "driver_id": "D006",
        "driver_name": "Neha Verma",
        "mobile": "+91 9654321078"
    },
    {
        "title": "Accident Alert",
        "description": "Vehicle #7890 encountered a collision near the central bridge. Assistance required immediately.",
        "time": "2:00 PM",
        "vehicle_no": "7890",
        "driver_id": "D007",
        "driver_name": "Arjun Verma",
        "mobile": "+91 9123001234"
    },
    {
        "title": "Accident Alert",
        "description": "Vehicle #8901 suffered an accident at the interstate junction. Emergency services notified.",
        "time": "2:15 PM",
        "vehicle_no": "8901",
        "driver_id": "D008",
        "driver_name": "Sunita Patel",
        "mobile": "+91 9033005678"
    },
    {
        "title": "Fuel Alert",
        "description": "Vehicle #9012 is critically low on fuel after a long journey. Refueling needed ASAP.",
        "time": "2:30 PM",
        "vehicle_no": "9012",
        "driver_id": "D009",
        "driver_name": "Rohan Desai",
        "mobile": "+91 9123123456"
    },
    {
        "title": "Tyre Puncture",
        "description": "Vehicle #1123 experienced a tyre puncture on the suburban road. Immediate repair required.",
        "time": "2:45 PM",
        "vehicle_no": "1123",
        "driver_id": "D010",
        "driver_name": "Manish Kumar",
        "mobile": "+91 9222334455"
    },
    {
        "title": "Maintenance Required",
        "description": "Vehicle #2123 is overdue for its scheduled maintenance. Preventive servicing is advised.",
        "time": "3:00 PM",
        "vehicle_no": "2123",
        "driver_id": "D011",
        "driver_name": "Kavita Reddy",
        "mobile": "+91 9333445566"
    },
    {
        "title": "Delay Alert",
        "description": "Vehicle #3123 is delayed due to ongoing construction work. A delay in delivery is expected.",
        "time": "3:15 PM",
        "vehicle_no": "3123",
        "driver_id": "D012",
        "driver_name": "Pooja Singh",
        "mobile": "+91 9444556677"
    },
    {
        "title": "Accident Alert",
        "description": "Vehicle #4123 was involved in an accident at a busy downtown intersection.",
        "time": "3:30 PM",
        "vehicle_no": "4123",
        "driver_id": "D013",
        "driver_name": "Rajesh Kumar",
        "mobile": "+91 9555667788"
    },
    {
        "title": "Other Emergency",
        "description": "Vehicle #5123 reports an engine malfunction. Technical assistance is required.",
        "time": "3:45 PM",
        "vehicle_no": "5123",
        "driver_id": "D014",
        "driver_name": "Reena Kapoor",
        "mobile": "+91 9666778899"
    },
    {
        "title": "Fuel Alert",
        "description": "Vehicle #6123 is running dangerously low on fuel. Immediate refuel recommended.",
        "time": "4:00 PM",
        "vehicle_no": "6123",
        "driver_id": "D015",
        "driver_name": "Nikhil Agarwal",
        "mobile": "+91 9777889900"
    },
    {
        "title": "Tyre Puncture",
        "description": "Vehicle #7123 has experienced a tyre puncture on the highway. Assistance required.",
        "time": "4:15 PM",
        "vehicle_no": "7123",
        "driver_id": "D016",
        "driver_name": "Anjali Mehta",
        "mobile": "+91 9888990011"
    },
    {
        "title": "Maintenance Required",
        "description": "Vehicle #8123 requires an urgent service checkup. Preventive maintenance is needed.",
        "time": "4:30 PM",
        "vehicle_no": "8123",
        "driver_id": "D017",
        "driver_name": "Suresh Patil",
        "mobile": "+91 9999001122"
    },
    {
        "title": "Delay Alert",
        "description": "Vehicle #9123 is currently stuck in traffic, leading to significant delays.",
        "time": "4:45 PM",
        "vehicle_no": "9123",
        "driver_id": "D018",
        "driver_name": "Deepa Nair",
        "mobile": "+91 9111222333"
    },
    {
        "title": "Accident Alert",
        "description": "Vehicle #1011 sustained damage in a recent collision. Immediate review is necessary.",
        "time": "5:00 PM",
        "vehicle_no": "1011",
        "driver_id": "D019",
        "driver_name": "Vijay Rao",
        "mobile": "+91 9222333444"
    },
    {
        "title": "Other Emergency",
        "description": "Vehicle #2022 has reported an unexpected system failure. Technical support needed.",
        "time": "5:15 PM",
        "vehicle_no": "2022",
        "driver_id": "D020",
        "driver_name": "Kiran Desai",
        "mobile": "+91 9333444555"
    }
]

# Flag to choose between using a larger red dot or an emoji.
use_emoji = True  # Set to False for large red dot indicator.

# Emergency Alerts UI Class with updated right-side accident indicator.
class EmergencyAlertUI(ctk.CTkFrame):
    def __init__(self, master, alerts_list):
        super().__init__(master, fg_color="#0E1E2C")
        self.alerts_list = alerts_list
        self.build_ui()

    def build_ui(self):
        # Configure grid layout for expansion.
        self.grid_columnconfigure(0, weight=1)

        # Heading Label.
        heading = ctk.CTkLabel(
            self,
            text="Emergency Alerts [Messages from Driver]",
            font=("Segoe UI", 32, "bold"),
            text_color="#FFFFFF"
        )
        heading.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")

        # Scrollable frame for alerts.
        self.scroll_frame = ctk.CTkScrollableFrame(self, corner_radius=10, fg_color="#0E1E2C")
        self.scroll_frame.grid(row=1, column=0, padx=20, pady=(10,20), sticky="nsew")
        self.grid_rowconfigure(1, weight=1)

        # Loop through each alert and create a card.
        for alert in self.alerts_list:
            card = ctk.CTkFrame(
                self.scroll_frame,
                corner_radius=10,
                fg_color="#162D3D",
                border_width=1,
                border_color="#1A85FF",
                width=800
            )
            card.pack(padx=10, pady=8, fill="x")
            card.pack_propagate(False)

            # For Accident Alerts, add a header with a right-side indicator.
            if alert["title"].lower() == "accident alert":
                header_frame = ctk.CTkFrame(
                    card,
                    fg_color="#162D3D",
                    corner_radius=0,
                    border_width=0
                )
                header_frame.pack(fill="x", padx=20, pady=(20, 5))

                # Title label on left side.
                title_label = ctk.CTkLabel(
                    header_frame,
                    text=alert["title"],
                    font=("Segoe UI", 20, "bold"),
                    text_color="#FFFFFF"
                )
                title_label.pack(side="left", anchor="w")

                # Right-side container to vertically center the indicator.
                if use_emoji:
                    emoji_container = ctk.CTkFrame(
                        header_frame,
                        fg_color="#162D3D",
                        width=50,
                        corner_radius=0
                    )
                    emoji_container.pack(side="right", fill="y", padx=10)
                    alert_emoji = ctk.CTkLabel(
                        emoji_container,
                        text="🚨",
                        font=("Segoe UI", 28),
                        text_color="#FF0000"
                    )
                    alert_emoji.pack(expand=True)
                else:
                    dot_container = ctk.CTkFrame(
                        header_frame,
                        fg_color="#162D3D",
                        width=50,
                        corner_radius=0
                    )
                    dot_container.pack(side="right", fill="y", padx=10)
                    red_dot_canvas = tk.Canvas(
                        dot_container,
                        width=25,
                        height=25,
                        bg="#162D3D",
                        highlightthickness=0
                    )
                    red_dot_canvas.pack(expand=True)
                    red_dot_canvas.create_oval(3, 3, 22, 22, fill="red", outline="red")
            else:
                # For non-accident alerts, simply add the title.
                title_label = ctk.CTkLabel(
                    card,
                    text=alert["title"],
                    font=("Segoe UI", 20, "bold"),
                    text_color="#FFFFFF"
                )
                title_label.pack(anchor="w", padx=20, pady=(20, 5))

            # Detailed alert message.
            details = (
                f"{alert['description']}\n\n"
                f"Vehicle No: {alert['vehicle_no']}\n"
                f"Driver ID: {alert['driver_id']}\n"
                f"Driver Name: {alert['driver_name']}\n"
                f"Mobile: {alert['mobile']}"
            )
            details_label = ctk.CTkLabel(
                card,
                text=details,
                font=("Segoe UI", 16),
                text_color="#C0C0C0",
                wraplength=700
            )
            details_label.pack(anchor="w", padx=20, pady=(5, 10))

            # Timestamp label.
            time_label = ctk.CTkLabel(
                card,
                text=alert["time"],
                font=("Segoe UI", 14),
                text_color="#808080"
            )
            time_label.pack(anchor="e", padx=20, pady=(0, 20))

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    # Initialize the main window and the Emergency Alerts UI.
    root = ctk.CTk()
    root.geometry("1000x600")
    root.title("Emergency Alerts")

    emergency_ui = EmergencyAlertUI(root, alerts)
    emergency_ui.pack(fill="both", expand=True)
    
    root.mainloop()
