
import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# --------------------------------------------------
# ENGINEERING CALCULATION FUNCTIONS
# --------------------------------------------------

def calculate_moment_of_area(width, height):
    I = (width * height**3) / 12
    return I


def calculate_max_deflection(force, length, youngs_modulus, moment_of_area):
    delta = (force * length**3) / (3 * youngs_modulus * moment_of_area)
    return delta


def calculate_max_stress(force, length, height, moment_of_area):
    c = height / 2
    sigma = (force * length * c) / moment_of_area
    return sigma


# --------------------------------------------------
# MATERIAL PROPERTIES
# --------------------------------------------------

materials = {
    "steel": {"E": 200e9, "yield_strength": 250e6},
    "aluminum": {"E": 69e9, "yield_strength": 276e6},
    "titanium": {"E": 116e9, "yield_strength": 880e6}
}


# --------------------------------------------------
# MAIN APPLICATION WINDOW
# --------------------------------------------------

window = tk.Tk()

window.title("Cantilever Beam Engineering Calculator")
window.geometry("900x650")
window.configure(bg="#F0F2F5")


# --------------------------------------------------
# MAIN CONTAINER AND PAGE NAVIGATION
# --------------------------------------------------

container = tk.Frame(window, bg="#F0F2F5")
container.pack(fill="both", expand=True)

pages = {}


def show_page(page_name):
    for page in pages.values():
        page.pack_forget()

    pages[page_name].pack(fill="both", expand=True)


# --------------------------------------------------
# INPUT PAGE
# --------------------------------------------------

input_page = tk.Frame(container, bg="#F0F2F5")
pages["input"] = input_page


# Application title

title = tk.Label(
    input_page,
    text="CANTILEVER BEAM ANALYZER",
    font=("Arial", 22, "bold"),
    bg="#F0F2F5",
    fg="#1B365D"
)

title.pack(pady=25)


# Beam specifications section

input_frame = tk.LabelFrame(
    input_page,
    text="BEAM SPECIFICATIONS",
    font=("Arial", 13, "bold"),
    bg="#F0F2F5",
    padx=20,
    pady=15
)

input_frame.pack(padx=30, pady=15, fill="x")


# Input fields

labels = [
    "Beam Length (m):",
    "Beam Width (m):",
    "Beam Height (m):",
    "Applied Force (N):",
    "Material (steel, aluminum, titanium):"
]

entries = []

for i, label_text in enumerate(labels):

    label = tk.Label(
        input_frame,
        text=label_text,
        font=("Arial", 11),
        bg="#F0F2F5"
    )

    label.grid(row=i, column=0, sticky="w", pady=8)

    entry = tk.Entry(
        input_frame,
        font=("Helvetica", 12),
        width=20,
        bg="white",
        fg="#1B365D",
        insertbackground="#1B365D"
    )

    entry.grid(row=i, column=1, padx=15, pady=8)

    entries.append(entry)


# --------------------------------------------------
# RESULTS PAGE
# --------------------------------------------------

results_page = tk.Frame(container, bg="#F0F2F5")
pages["results"] = results_page


# Results title

results_title = tk.Label(
    results_page,
    text="ENGINEERING RESULTS",
    font=("Arial", 22, "bold"),
    bg="#F0F2F5",
    fg="#1B365D"
)

results_title.pack(pady=30)


# Results display

results_label = tk.Label(
    results_page,
    text="Your engineering results will appear here.",
    font=("Arial", 12),
    bg="#F0F2F5",
    fg="#1B365D",
    justify="left"
)

results_label.pack(pady=30)


# Back button

back_button = tk.Button(
    results_page,
    text="BACK TO BEAM SPECIFICATIONS",
    font=("Arial", 11, "bold"),
    bg="#1B365D",
    fg="#1B365D",
    activebackground="#2E5A88",
    activeforeground="white",
    relief="raised",
    borderwidth=2,
    padx=15,
    pady=10,
    command=lambda: show_page("input")
)

back_button.pack(pady=20)

# --------------------------------------------------
# BEAM VISUALIZATION PAGE
# --------------------------------------------------

visualization_page = tk.Frame(
    container,
    bg="#F0F2F5"
)

pages["visualization"] = visualization_page


# Visualization title

visualization_title = tk.Label(
    visualization_page,
    text="BEAM DEFLECTION VISUALIZATION",
    font=("Arial", 20, "bold"),
    bg="#F0F2F5",
    fg="#1B365D"
)

visualization_title.pack(pady=20)


# Graph container

graph_frame = tk.Frame(
    visualization_page,
    bg="white"
)

graph_frame.pack(
    padx=25,
    pady=15,
    fill="both",
    expand=True
)


# Back button

back_to_results = tk.Button(
    visualization_page,
    text="BACK TO ENGINEERING RESULTS",
    font=("Arial", 11, "bold"),
    bg="#1B365D",
    fg="#1B365D",
    activebackground="#2E5A88",
    activeforeground="#1B365D",
    relief="raised",
    borderwidth=2,
    padx=15,
    pady=10,
    command=lambda: show_page("results")
)

back_to_results.pack(pady=15)
def create_beam_graph(length, force, E, I):

    # Clear previous graph
    for widget in graph_frame.winfo_children():
        widget.destroy()

    # Generate positions along the beam
    x = np.linspace(0, length, 100)

    # Calculate deflection
    y_deflected = (
        -force * x**2 * (3 * length - x)
    ) / (6 * E * I) * 1000

    # Original beam position
    y_original = np.zeros(100)

    # Create Matplotlib figure
    fig = Figure(figsize=(8, 4), dpi=100)

    ax = fig.add_subplot(111)

    # Fixed support
    ax.axvline(
        x=0,
        color="black",
        linewidth=10,
        label="Fixed Support"
    )

    # Original beam
    ax.plot(
        x,
        y_original,
        color="navy",
        linewidth=5,
        label="Original Beam"
    )

    # Deflected beam
    ax.plot(
        x,
        y_deflected,
        color="royalblue",
        linewidth=5,
        label="Deflected Beam"
    )

    # Force annotation
    ax.annotate(
        f"F = {force} N",
        xy=(length, y_deflected[-1]),
        xytext=(length, 0),
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold",
        color="crimson",
        arrowprops=dict(
            arrowstyle="-|>",
            color="crimson",
            lw=2.5,
            mutation_scale=18
        )
    )

    # Title and labels
    ax.set_title(
        "CANTILEVER BEAM ANALYSIS",
        fontsize=15,
        fontweight="bold",
        pad=20
    )

    ax.set_xlabel("Beam Length (m)", fontweight="bold")
    ax.set_ylabel("Vertical Deflection (mm)", fontweight="bold")

    # Grid
    ax.grid(
        True,
        linestyle="--",
        linewidth=0.8,
        alpha=0.35
    )

    # Legend
    ax.legend(loc="best")

    # Improve appearance
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout()

    # Embed graph inside Tkinter
    canvas = FigureCanvasTkAgg(
        fig,
        master=graph_frame
    )

    canvas.draw()

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )
# --------------------------------------------------
# BEAM CALCULATION
# --------------------------------------------------

def calculate_beam():

    try:
        length = float(entries[0].get())
        width = float(entries[1].get())
        height = float(entries[2].get())
        force = float(entries[3].get())

        material_choice = entries[4].get().lower().strip()

        # Validate numerical inputs

        if length <= 0 or width <= 0 or height <= 0 or force <= 0:
            messagebox.showerror(
                "Invalid Input",
                "All numerical values must be greater than zero."
            )
            return

        # Validate material

        if material_choice not in materials:
            messagebox.showerror(
                "Invalid Material",
                "Choose steel, aluminum, or titanium."
            )
            return

        # Retrieve material properties

        E = materials[material_choice]["E"]
        yield_str = materials[material_choice]["yield_strength"]

        # Perform calculations

        I = calculate_moment_of_area(width, height)

        max_deflection = calculate_max_deflection(
            force, length, E, I
        )

        max_stress = calculate_max_stress(
            force, length, height, I
        )

        safety_factor = yield_str / max_stress

        # Update engineering results table

        for item in results_table.get_children():
            results_table.delete(item)

        table_data = [
            ("Material", material_choice.capitalize(), "-"),
            ("Beam Length", f"{length:.4f}", "m"),
            ("Beam Width", f"{width:.4f}", "m"),
            ("Beam Height", f"{height:.4f}", "m"),
            ("Applied Force", f"{force:.2f}", "N"),
            ("Young's Modulus", f"{E:.3e}", "Pa"),
            ("Second Moment of Area", f"{I:.6e}", "m⁴"),
            ("Maximum Deflection", f"{max_deflection * 1000:.6f}", "mm"),
            ("Maximum Bending Stress", f"{max_stress / 1e6:.6f}", "MPa"),
            ("Yield Strength", f"{yield_str / 1e6:.2f}", "MPa"),
            ("Factor of Safety", f"{safety_factor:.2f}", "-")
        ]

        for row in table_data:
            results_table.insert("", "end", values=row)


        # Display results

        results_label.config(
            text=(
                f"Selected Material: {material_choice.capitalize()}\n\n"
                f"Second Moment of Area: {I:.6e} m⁴\n\n"
                f"Maximum Deflection: {max_deflection * 1000:.6f} mm\n\n"
                f"Maximum Bending Stress: {max_stress / 1e6:.6f} MPa\n\n"
                f"Factor of Safety: {safety_factor:.2f}\n\n"
                f"Young's Modulus: {E:.3e} Pa\n\n"
                f"Yield Strength: {yield_str / 1e6:.2f} MPa\n\n"
                + (
                    "WARNING: Yield strength is exceeded."
                    if safety_factor < 1
                    else "The calculated stress is below the material's yield strength."
                )
            )
        )

        # Create beam visualization
        create_beam_graph(length, force, E, I)

        # Navigate to results page
        show_page("results")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numerical values for beam dimensions and force."
        )



# --------------------------------------------------
# CALCULATE BUTTON
# --------------------------------------------------

calculate_button = tk.Button(
    input_page,
    text="CALCULATE BEAM",
    font=("Arial", 12, "bold"),
    bg="#1B365D",
    fg="#1B365D",
    activebackground="#2E5A88",
    activeforeground="white",
    relief="raised",
    borderwidth=2,
    padx=20,
    pady=10,
    command=calculate_beam
)

calculate_button.pack(pady=20)

visualization_button = tk.Button(
    results_page,
    text="VIEW BEAM VISUALIZATION",
    font=("Arial", 11, "bold"),
    bg="#1B365D",
    fg="#1B365D",
    activebackground="#2E5A88",
    activeforeground="white",
    relief="raised",
    borderwidth=2,
    padx=15,
    pady=10,
    command=lambda: show_page("visualization")
)

visualization_button.pack(pady=10)

# RESULTS TABLE PAGE

table_page = tk.Frame(container, bg="#F0F2F5")
pages["table"] = table_page

table_title = tk.Label(
    table_page,
    text="ENGINEERING RESULTS TABLE",
    font=("Arial", 20, "bold"),
    bg="#F0F2F5",
    fg="#1B365D"
)
table_title.pack(pady=25)

# Create table
columns = ("Parameter", "Value", "Unit")

results_table = ttk.Treeview(
    table_page,
    columns=columns,
    show="headings",
    height=8
)

results_table.heading("Parameter", text="PARAMETER")
results_table.heading("Value", text="VALUE")
results_table.heading("Unit", text="UNIT")

results_table.column("Parameter", width=250, anchor="center")
results_table.column("Value", width=200, anchor="center")
results_table.column("Unit", width=150, anchor="center")

results_table.pack(pady=20)

back_to_visualization = tk.Button(
    table_page,
    text="BACK TO VISUALIZATION",
    font=("Arial", 11, "bold"),
    bg="#1B365D",
    fg="#1B365D",
    activebackground="#2E5A88",
    activeforeground="white",
    relief="raised",
    borderwidth=2,
    padx=15,
    pady=10,
    command=lambda: show_page("visualization")
)
back_to_visualization.pack(pady=15)

table_button = tk.Button(
    results_page,
    text="VIEW RESULTS TABLE",
    font=("Arial", 11, "bold"),
    bg="#1B365D",
    fg="#1B365D",
    activebackground="#2E5A88",
    activeforeground="white",
    relief="raised",
    borderwidth=2,
    padx=15,
    pady=10,
    command=lambda: show_page("table")
)
table_button.pack(pady=10)


# --------------------------------------------------
# START APPLICATION
# --------------------------------------------------

show_page("input")

window.mainloop()
