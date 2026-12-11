# -*- coding: utf-8 -*-
import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import firebase_admin
from firebase_admin import credentials, db

# Initialize Firebase (adjust with your Firebase credentials)
try:
    firebase_admin.get_app()
except ValueError:
    cred = credentials.Certificate("transporteye-dd645-firebase-adminsdk-fbsvc-b04dec4dd0.json")
    firebase_admin.initialize_app(cred, {
        'databaseURL': 'https://transporteye-dd645-default-rtdb.firebaseio.com/'
    })

# Set Matplotlib to use "Segoe UI" for consistency.
plt.rcParams['font.family'] = "Segoe UI"

class ProfitLossUI(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.route_data = []  # To store fetched data
        self.total_profit = 0  # To store total profit
        self.fetch_data_from_firebase()  # Fetch data from Firebase
        self.build_ui()

    def fetch_data_from_firebase(self):
        # Fetch route data from Firebase
        profit_loss_ref = db.reference("ProfitAndLoss")
        firebase_data = profit_loss_ref.get()

        if firebase_data:
            self.route_data = []
            self.total_profit = 0
            for route_id, data in firebase_data.items():
                revenue = float(data.get("Revenue", 0))
                expenses = float(data.get("Cost", 0))
                profit = float(data.get("Profit", 0))
                self.route_data.append((route_id, f"₹{revenue:.2f} ", f"₹{expenses:.2f} ", f"₹{profit:.2f}"))
                self.total_profit += profit
            # Append total profit row
            self.route_data.append(("Total", "-", "-", f"₹{self.total_profit:.2f} "))
        else:
            self.route_data = [("No data available", "-", "-", "-")]

    def build_ui(self):
        # Add a window heading
        heading_label = ctk.CTkLabel(
            self,
            text="Route-Wise Profit & Loss Report",
            font=("Segoe UI", 28, "bold"),
            text_color="#FFFFFF"
        )
        heading_label.pack(pady=(10, 20))

        # Create a Tabview with two tabs: "Table" and "Graphs".
        tabview = ctk.CTkTabview(self, width=950)
        tabview.pack(padx=20, pady=20, fill="both", expand=True)
        tabview.add("Table")
        tabview.add("Graphs")

        self.build_table(tabview.tab("Table"))
        self.build_graphs(tabview.tab("Graphs"))

    def build_table(self, parent):
        # Create a scrollable frame for the table.
        scroll_frame = ctk.CTkScrollableFrame(parent, width=900)
        scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Create the header frame for column titles.
        header_frame = ctk.CTkFrame(scroll_frame)
        header_frame.pack(fill="x", padx=10, pady=5)
        columns = ["Route ID", "Revenue", "Expenses", "Profit"]
        for i, col in enumerate(columns):
            lbl = ctk.CTkLabel(
                header_frame,
                text=col,
                font=("Segoe UI", 12, "bold"),
                text_color="#FFFFFF",
                fg_color="#162D3D"
            )
            lbl.grid(row=0, column=i, padx=5, pady=5, sticky="nsew")
            header_frame.grid_columnconfigure(i, weight=1)

        # Create a separate frame for the data rows.
        rows_frame = ctk.CTkFrame(scroll_frame)
        rows_frame.pack(fill="x", padx=10, pady=5)
        for r, row in enumerate(self.route_data):
            for c, value in enumerate(row):
                cell = ctk.CTkLabel(
                    rows_frame,
                    text=value,
                    font=("Segoe UI", 12),
                    text_color="#FFFFFF",
                    fg_color="#162D3D" if r < len(self.route_data) - 1 else "#1E90FF"
                )
                cell.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")
                rows_frame.grid_columnconfigure(c, weight=1)

    def build_graphs(self, parent):
        # Process the route data to extract numerical values.
        route_ids = []
        profit = []

        for row in self.route_data[:-1]:  # Exclude the total row
            route_ids.append(row[0])
            profit_val = float(row[3].replace("₹", ""))
            profit.append(profit_val)

        # Create a Matplotlib figure with dark background
        fig, ax = plt.subplots(figsize=(12, 6))
        fig.patch.set_facecolor('#1A1A1A')
        ax.set_facecolor('#1A1A1A')

        # Color logic: Green for Profit, Red for Loss
        bar_colors = ['#00C853' if val >= 0 else '#D50000' for val in profit]

        # Bar chart
        bars = ax.bar(route_ids, profit, color=bar_colors, edgecolor="#CCCCCC", width=0.6)

        # Add value labels on bars
        for bar, value in zip(bars, profit):
            ax.annotate(f"₹{value:.2f} Cr",
                        xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
                        xytext=(0, 8),  # Offset text above bar
                        textcoords="offset points",
                        ha='center', va='bottom',
                        color='white', fontsize=10, fontname="Segoe UI")

        # Titles and labels
        ax.set_title("Route-Wise Profit Comparison", fontsize=16, fontname="Segoe UI", color="#FFFFFF")
        ax.set_xlabel("Routes", fontsize=13, color="#FFFFFF")
        ax.set_ylabel("Profit (₹ in Cr)", fontsize=13, color="#FFFFFF")
        ax.tick_params(axis='x', colors='white', rotation=30)
        ax.tick_params(axis='y', colors='white')

        # Add gridlines
        ax.yaxis.grid(True, color='#333333', linestyle='--', linewidth=0.7)
        ax.set_axisbelow(True)  # Grid below bars

        # Embed the Matplotlib figure in the Tkinter interface.
        canvas = FigureCanvasTkAgg(fig, master=parent)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)


# If run directly, open the ProfitLossUI window.
if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("dark-blue")
    root = ctk.CTk()
    root.geometry("1000x700")
    root.title("Route-Wise Profit & Loss Report")
    profit_ui = ProfitLossUI(root)
    profit_ui.pack(fill="both", expand=True)
    root.mainloop()
