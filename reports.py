import firebase_admin
from firebase_admin import credentials, db
from fpdf import FPDF
import os
import webbrowser
import customtkinter as ctk

# -----------------------------
# Initialize Firebase with your service account and database URL
if not firebase_admin._apps:
    cred = credentials.Certificate("transporteye-dd645-firebase-adminsdk-fbsvc-b04dec4dd0.json")
    firebase_admin.initialize_app(cred, {
        'databaseURL': 'https://transporteye-dd645-default-rtdb.firebaseio.com/'
    })


# -----------------------------
# Function to fetch only the important vehicle fields for route setting
def fetch_vehicle_data():
    ref = db.reference("Vehicle")  # Use the "Vehicle" node (adjust the path if needed)
    vehicles = ref.get()
    
    vehicle_list = []
    if vehicles:
        for vid, details in vehicles.items():
            vehicle_list.append([
                vid,                                        # Vehicle ID
                details.get("Capacity", "N/A"),             # Capacity
                details.get("Fuel Type", "N/A"),            # Fuel Type
                details.get("Fitness Expiry", "N/A"),       # Fitness Expiry
                details.get("Registration Number", "N/A"),  # Registration Number
                details.get("Vehicle Type", "N/A")          # Vehicle Type
            ])
    return vehicle_list

# -----------------------------
# Create a Class for the Main UI Window
class VehicleReportApp(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.grid(sticky="nsew")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Create a centered heading label
        heading = ctk.CTkLabel(self, text="TransportEYE - Vehicle Report", font=("Arial", 20, "bold"))
        heading.pack(pady=20)
        
        # Create the "Create Report" button in the center
        create_report_button = ctk.CTkButton(self, text="Create Report", command=self.generate_pdf, width=200)
        create_report_button.pack(pady=20)
        
        # Bottom Frame for "Create New Report" Button
        bottom_frame = ctk.CTkFrame(self)
        bottom_frame.pack(side="bottom", fill="x", pady=10)

        new_report_button = ctk.CTkButton(bottom_frame, text="Create New Report", command=self.generate_pdf, width=200)
        new_report_button.pack(pady=10)

    # -----------------------------
    # Method to generate the PDF report
    def generate_pdf(self):
        vehicle_data = fetch_vehicle_data()
        if not vehicle_data:
            print("No vehicle data found!")
            return
        
        # Create a landscape-oriented PDF
        pdf = FPDF(orientation="L")
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()
        
        # Header
        pdf.set_fill_color(50, 50, 150)  # Dark Blue
        pdf.set_text_color(255, 255, 255)  # White text
        pdf.set_font("Arial", "B", 16)
        pdf.cell(0, 15, "Vehicle Report", ln=True, align="C", fill=True)
        pdf.ln(10)
        
        # Table Header
        pdf.set_fill_color(200, 200, 200)  # Light Gray
        pdf.set_text_color(0, 0, 0)  # Black text
        pdf.set_font("Arial", "B", 12)
        headers = ["Vehicle ID", "Capacity", "Fuel Type", "Fitness Expiry", "Reg. No.", "Vehicle Type"]
        col_width = 277 / len(headers)
        for header in headers:
            pdf.cell(col_width, 10, header, border=1, align="C", fill=True)
        pdf.ln()
        
        # Table Rows with alternating colors
        pdf.set_font("Arial", "", 12)
        alternate = False
        for row in vehicle_data:
            pdf.set_fill_color(230, 230, 250) if alternate else pdf.set_fill_color(255, 255, 255)
            alternate = not alternate
            for value in row:
                pdf.cell(col_width, 10, str(value), border=1, align="C", fill=True)
            pdf.ln()
        
        # Output the PDF
        pdf_file = "vehicle_report.pdf"
        pdf.output(pdf_file)
        print("Vehicle report generated successfully.")
        file_path = os.path.abspath(pdf_file)
        webbrowser.open("file://" + file_path)


# -----------------------------
# Run the app
if __name__ == "__main__":
    root = ctk.CTk()
    root.geometry("800x600")
    root.title("Vehicle Report")
    app = VehicleReportApp(root)
    root.mainloop()
