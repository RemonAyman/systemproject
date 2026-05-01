import tkinter as tk
from tkinter import ttk, messagebox
import threading
from data_generator import generate_patient_data
from simulation import HospitalSimulation
from analytics import plot_comparison, get_summary_report
import os
from PIL import Image, ImageTk

class TriageApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Hospital Triage Simulation")
        self.root.geometry("1100x800")
        self.root.configure(bg="#f0f2f5")

        self.setup_ui()

    def setup_ui(self):
        # Header
        header = tk.Label(self.root, text="Smart Hospital Triage Dashboard", font=("Helvetica", 24, "bold"), bg="#1a73e8", fg="white", pady=15)
        header.pack(fill=tk.X)

        main_frame = tk.Frame(self.root, bg="#f0f2f5", padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Control Panel
        control_frame = tk.LabelFrame(main_frame, text="Simulation Parameters", font=("Helvetica", 12, "bold"), bg="white", padx=15, pady=15)
        control_frame.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(control_frame, text="Patient Count:", bg="white").pack(anchor=tk.W)
        self.patient_count = tk.Entry(control_frame)
        self.patient_count.insert(0, "1000")
        self.patient_count.pack(fill=tk.X, pady=5)

        tk.Label(control_frame, text="Doctor Count:", bg="white").pack(anchor=tk.W)
        self.doctor_count = tk.Entry(control_frame)
        self.doctor_count.insert(0, "5")
        self.doctor_count.pack(fill=tk.X, pady=5)

        tk.Label(control_frame, text="Arrival Rate (λ):", bg="white").pack(anchor=tk.W)
        self.lambda_rate = tk.Entry(control_frame)
        self.lambda_rate.insert(0, "0.5")
        self.lambda_rate.pack(fill=tk.X, pady=5)

        tk.Label(control_frame, text="System Type:", bg="white").pack(anchor=tk.W)
        self.system_type = ttk.Combobox(control_frame, values=["ALL (Compare)", "FIFO", "Priority", "Smart"])
        self.system_type.current(0)
        self.system_type.pack(fill=tk.X, pady=5)

        self.run_btn = tk.Button(control_frame, text="Run Simulation", command=self.start_simulation, bg="#34a853", fg="white", font=("Helvetica", 12, "bold"), pady=10)
        self.run_btn.pack(fill=tk.X, pady=20)

        self.progress_label = tk.Label(control_frame, text="Ready", bg="white", fg="#666")
        self.progress_label.pack()

        # Results Panel
        self.results_frame = tk.LabelFrame(main_frame, text="Analysis & Results", font=("Helvetica", 12, "bold"), bg="white", padx=15, pady=15)
        self.results_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(20, 0))

        self.results_text = tk.Text(self.results_frame, height=12, font=("Courier", 10))
        self.results_text.pack(fill=tk.X)

        self.img_label = tk.Label(self.results_frame, bg="white")
        self.img_label.pack(fill=tk.BOTH, expand=True, pady=10)

    def start_simulation(self):
        self.run_btn.config(state=tk.DISABLED)
        self.progress_label.config(text="Simulating... please wait", fg="orange")
        self.results_text.delete("1.0", tk.END)
        
        # Run in thread to keep GUI responsive
        thread = threading.Thread(target=self.run_process)
        thread.start()

    def run_process(self):
        try:
            num_patients = int(self.patient_count.get())
            num_doctors = int(self.doctor_count.get())
            l_rate = float(self.lambda_rate.get())
            mode = self.system_type.get()

            # 1. Generate Data
            patients = generate_patient_data(num_patients, arrival_rate_lambda=l_rate)
            
            results = []
            strategies = ["FIFO", "Priority", "Smart"] if mode == "ALL (Compare)" else [mode]
            
            for strat in strategies:
                self.root.after(0, lambda s=strat: self.progress_label.config(text=f"Running {s}..."))
                sim = HospitalSimulation(patients, num_doctors, strategy=strat)
                res = sim.run()
                results.append(res)

            # 2. Analytics
            plot_comparison(results)
            report = get_summary_report(results)
            
            # 3. Update UI
            self.root.after(0, lambda: self.finish_simulation(report))
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", str(e)))
            self.root.after(0, lambda: self.run_btn.config(state=tk.NORMAL))

    def finish_simulation(self, report):
        self.results_text.insert(tk.END, report)
        self.progress_label.config(text="Completed Successfully", fg="green")
        self.run_btn.config(state=tk.NORMAL)
        
        # Show comparison plot
        img_path = "results/wait_time_comparison.png"
        if os.path.exists(img_path):
            img = Image.open(img_path)
            img = img.resize((600, 360), Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            self.img_label.config(image=photo)
            self.img_label.image = photo

if __name__ == "__main__":
    root = tk.Tk()
    app = TriageApp(root)
    root.mainloop()
