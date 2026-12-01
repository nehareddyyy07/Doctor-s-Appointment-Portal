import math
import tkinter as tk
from tkinter import messagebox, ttk

try:
    import geocoder
except ImportError:
    geocoder = None


DEFAULT_TIMESLOTS = [
    "10:00 AM - 11:00 AM",
    "12:00 PM - 1:00 PM",
    "3:00 PM - 4:00 PM",
    "5:00 PM - 6:00 PM",
]

SPECIALTIES = (
    "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)",
    "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)",
    "CARDIOLOGIST (HEART...)",
    "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)",
    "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)",
)

BLOOD_GROUPS = ("A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-")


def _with_default_slots(doctors):
    """Map a list of doctor names to default appointment timeslots."""
    return {doc: list(DEFAULT_TIMESLOTS) for doc in doctors}


# Major cities in India and corresponding doctors with timeslots for each specialty
DOCTOR_DATA = {
    "Mumbai": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": {
            "Dr. A Sharma": ["10:00 AM - 11:00 AM", "2:00 PM - 3:00 PM"],
            "Dr. R Mehta": ["11:00 AM - 12:00 PM", "3:00 PM - 4:00 PM"],
            "Dr. K Singh": ["12:00 PM - 1:00 PM", "4:00 PM - 5:00 PM"],
        },
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": {
            "Dr. P Kulkarni": ["9:00 AM - 10:00 AM", "2:00 PM - 3:00 PM"],
            "Dr. D Patil": ["10:00 AM - 11:00 AM", "3:00 PM - 4:00 PM"],
        },
        "CARDIOLOGIST (HEART...)": {
            "Dr. A Desai": ["11:00 AM - 12:00 PM", "5:00 PM - 6:00 PM"],
            "Dr. S Shah": ["12:00 PM - 1:00 PM", "6:00 PM - 7:00 PM"],
        },
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": {
            "Dr. N Iyer": ["9:00 AM - 10:00 AM", "4:00 PM - 5:00 PM"],
            "Dr. M Joshi": ["10:00 AM - 11:00 AM", "5:00 PM - 6:00 PM"],
        },
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": {
            "Dr. T Shetty": ["8:00 AM - 9:00 AM", "12:00 PM - 1:00 PM"],
            "Dr. G Naik": ["9:00 AM - 10:00 AM", "1:00 PM - 2:00 PM"],
        },
    },
    "Delhi": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": _with_default_slots(
            ["Dr. M Singh", "Dr. A Kapoor"]
        ),
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": _with_default_slots(
            ["Dr. K Aggarwal", "Dr. V Bhalla"]
        ),
        "CARDIOLOGIST (HEART...)": _with_default_slots(
            ["Dr. B Gupta", "Dr. S Mishra"]
        ),
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": _with_default_slots(
            ["Dr. R Sharma", "Dr. P Verma"]
        ),
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": _with_default_slots(
            ["Dr. A Bansal", "Dr. R Gupta"]
        ),
    },
    "Hyderabad": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": _with_default_slots(
            ["Dr. A Shannu", "Dr. S Amulya", "Dr. K Singh"]
        ),
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": _with_default_slots(
            ["Dr. P Hansika", "Dr. F Ram"]
        ),
        "CARDIOLOGIST (HEART...)": _with_default_slots(
            ["Dr. B Samantha", "Dr. H Akhil"]
        ),
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": _with_default_slots(
            ["Dr. M Raviteja", "Dr. M Ramya"]
        ),
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": _with_default_slots(
            ["Dr. A Ganesh", "Dr. S Pooja"]
        ),
    },
    "Karimnagar": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": _with_default_slots(
            ["Dr. R Praphul", "Dr. A Sam"]
        ),
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": _with_default_slots(
            ["Dr. K Shasank", "Dr. V Vyshnavi"]
        ),
        "CARDIOLOGIST (HEART...)": _with_default_slots(
            ["Dr. B Mounika", "Dr. D Rahul Chandra"]
        ),
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": _with_default_slots(
            ["Dr. D Neha", "Dr. P Surya"]
        ),
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": _with_default_slots(
            ["Dr. A Divya", "Dr. D Vinay"]
        ),
    },
    "Warangal": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": _with_default_slots(
            ["Dr. J Suraj", "Dr. R Ram", "Dr. K Manvika"]
        ),
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": _with_default_slots(
            ["Dr. P Priya", "Dr. D Kumar"]
        ),
        "CARDIOLOGIST (HEART...)": _with_default_slots(
            ["Dr. A Gowtham", "Dr. S Nishi"]
        ),
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": _with_default_slots(
            ["Dr. N Nagarjuna", "Dr. M Chaitanya"]
        ),
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": _with_default_slots(
            ["Dr. T Shoba", "Dr. G Nishanth"]
        ),
    },
    "Nizamabad": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": _with_default_slots(
            ["Dr. M Singh", "Dr. A Kapoor"]
        ),
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": _with_default_slots(
            ["Dr. K Aggarwal", "Dr. V Bhalla"]
        ),
        "CARDIOLOGIST (HEART...)": _with_default_slots(
            ["Dr. B Gupta", "Dr. S Mishra"]
        ),
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": _with_default_slots(
            ["Dr. R Sharma", "Dr. P Verma"]
        ),
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": _with_default_slots(
            ["Dr. A Bansal", "Dr. R Gupta"]
        ),
    },
    "Guntur": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": _with_default_slots(
            ["Dr. A Manoj", "Dr. R Chakri", "Dr. Ruby"]
        ),
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": _with_default_slots(
            ["Dr. A Veeresh", "Dr. S Amrutha"]
        ),
        "CARDIOLOGIST (HEART...)": _with_default_slots(
            ["Dr. V Bharath", "Dr. S Laxman"]
        ),
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": _with_default_slots(
            ["Dr. N Sunny", "Dr. M Bunny"]
        ),
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": _with_default_slots(
            ["Dr. T Vinod", "Dr. G Mounika"]
        ),
    },
    "Vijayawada": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": _with_default_slots(
            ["Dr. M Moksha", "Dr. A Mallika"]
        ),
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": _with_default_slots(
            ["Dr. K Hamsa", "Dr. V Pavan"]
        ),
        "CARDIOLOGIST (HEART...)": _with_default_slots(
            ["Dr. B Gopal", "Dr. S James"]
        ),
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": _with_default_slots(
            ["Dr. R Bhuvi", "Dr. P Arjun"]
        ),
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": _with_default_slots(
            ["Dr. A Shahid", "Dr. R Bhavana"]
        ),
    },
    "Nellore": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": _with_default_slots(
            ["Dr. A Nowsheen", "Dr. R Shyam", "Dr. K Singh"]
        ),
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": _with_default_slots(
            ["Dr. P Prasad", "Dr. D Sathish"]
        ),
        "CARDIOLOGIST (HEART...)": _with_default_slots(
            ["Dr. A Safia", "Dr. S Azarudin"]
        ),
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": _with_default_slots(
            ["Dr. N Manikanta", "Dr. M Prasanna"]
        ),
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": _with_default_slots(
            ["Dr. T Jathin", "Dr. G Mamatha"]
        ),
    },
    "Thirupathi": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": _with_default_slots(
            ["Dr. M Ramu Roy", "Dr. A Soniya"]
        ),
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": _with_default_slots(
            ["Dr. K Alok", "Dr. V Ronaldo"]
        ),
        "CARDIOLOGIST (HEART...)": _with_default_slots(
            ["Dr. B Indhu", "Dr. S Vishnu"]
        ),
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": _with_default_slots(
            ["Dr. R Deepthi", "Dr. P Pavani"]
        ),
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": _with_default_slots(
            ["Dr. A Chanti", "Dr. R Madhu"]
        ),
    },
    "Ongole": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": _with_default_slots(
            ["Dr. CH Rudhvi", "Dr. R Jay Shankar", "Dr. K Jyothi"]
        ),
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": _with_default_slots(
            ["Dr. P Srilakshmi", "Dr. D Nageswara Rao"]
        ),
        "CARDIOLOGIST (HEART...)": _with_default_slots(
            ["Dr. A Mallikarjuma", "Dr. S Lakshmi"]
        ),
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": _with_default_slots(
            ["Dr. N Yasaswi", "Dr. M Tej"]
        ),
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": _with_default_slots(
            ["Dr. T Mounika", "Dr. G Ganesh"]
        ),
    },
    "Vishakapatnam": {
        "DERMATOLOGIST (SKIN CARE, PIMPLES, OILY FACES...)": _with_default_slots(
            ["Dr. M Singh", "Dr. A Kapoor"]
        ),
        "PULMONOLOGIST (LUNGS, RESPIRATORY SYSTEM...)": _with_default_slots(
            ["Dr. K Aggarwal", "Dr. V Bhalla"]
        ),
        "CARDIOLOGIST (HEART...)": _with_default_slots(
            ["Dr. B Gupta", "Dr. S Mishra"]
        ),
        "OTOLARYNGOLOGIST (EAR, NOSE, THROAT...)": _with_default_slots(
            ["Dr. R Sharma", "Dr. P Verma"]
        ),
        "GENERAL PHYSICIAN (WIDE RANGE OF MEDICINES)": _with_default_slots(
            ["Dr. A Bansal", "Dr. R Gupta"]
        ),
    },
}

CITIES = list(DOCTOR_DATA.keys())
CITY_LOOKUP = {city.lower(): city for city in CITIES}


def resolve_city(raw_location):
    """Resolve a city name (including 'City, State, Country' format) to a known city key."""
    cleaned = raw_location.strip()
    if not cleaned:
        return None
    candidate = cleaned.split(",")[0].strip().lower()
    return CITY_LOOKUP.get(candidate)


def validate_signup_details(username, email, password):
    """Validate sign-up form fields."""
    if not username.strip():
        messagebox.showerror("Input Error", "Please enter a username.")
        return False

    email_clean = email.strip()
    if "@" not in email_clean:
        messagebox.showerror("Input Error", "Please enter a valid email.")
        return False
    local_part, _, domain_part = email_clean.partition("@")
    if not local_part or "." not in domain_part or domain_part.startswith(".") or domain_part.endswith("."):
        messagebox.showerror("Input Error", "Please enter a valid email.")
        return False

    if len(password.strip()) < 6:
        messagebox.showerror("Input Error", "Password must be at least 6 characters long.")
        return False

    return True


class DoctorAppointmentApp:
    """Unified Tkinter application for patient registration, treatment details, and doctor booking."""

    def __init__(self, root):
        self.root = root
        self.root.title("PATIENT DETAILS")
        self.patient_info = {}
        self.signup_win = None
        self.treatment_win = None
        self.doctor_win = None

        self._build_patient_window()

    def _build_patient_window(self):
        tk.Button(self.root, text="Sign Up", command=self.open_signup_window).grid(
            row=0, column=3, padx=10, pady=10, sticky="e"
        )

        tk.Label(self.root, text="NAME").grid(row=1, column=0, padx=10, pady=8, sticky="w")
        self.name_entry = tk.Entry(self.root)
        self.name_entry.grid(row=1, column=1, columnspan=2, padx=10, pady=8, sticky="ew")

        tk.Label(self.root, text="GENDER").grid(row=2, column=0, padx=10, pady=8, sticky="w")
        self.gender_var = tk.StringVar(master=self.root, value="")
        tk.Radiobutton(self.root, text="MALE", value="Male", variable=self.gender_var).grid(row=2, column=1, sticky="w")
        tk.Radiobutton(self.root, text="FEMALE", value="Female", variable=self.gender_var).grid(row=2, column=2, sticky="w")
        tk.Radiobutton(self.root, text="OTHERS", value="Others", variable=self.gender_var).grid(row=2, column=3, sticky="w")

        tk.Label(self.root, text="AGE").grid(row=3, column=0, padx=10, pady=8, sticky="w")
        self.age_entry = tk.Entry(self.root)
        self.age_entry.grid(row=3, column=1, columnspan=2, padx=10, pady=8, sticky="ew")

        tk.Label(self.root, text="MOBILE NUMBER").grid(row=4, column=0, padx=10, pady=8, sticky="w")
        self.mobile_entry = tk.Entry(self.root)
        self.mobile_entry.grid(row=4, column=1, columnspan=2, padx=10, pady=8, sticky="ew")

        tk.Label(self.root, text="BLOOD GROUP").grid(row=5, column=0, padx=10, pady=8, sticky="w")
        self.blood_group_var = tk.StringVar(master=self.root, value="")
        self.blood_group_combo = ttk.Combobox(
            self.root,
            textvariable=self.blood_group_var,
            values=BLOOD_GROUPS,
            state="readonly",
        )
        self.blood_group_combo.grid(row=5, column=1, columnspan=2, padx=10, pady=8, sticky="ew")

        tk.Label(self.root, text="WEIGHT (kg)").grid(row=6, column=0, padx=10, pady=8, sticky="w")
        self.weight_entry = tk.Entry(self.root)
        self.weight_entry.grid(row=6, column=1, columnspan=2, padx=10, pady=8, sticky="ew")

        tk.Button(self.root, text="NEXT", command=self.open_treatment_window).grid(
            row=7, column=2, padx=10, pady=12, ipadx=15, ipady=5
        )

    def open_signup_window(self):
        if self.signup_win is not None and self.signup_win.winfo_exists():
            self.signup_win.lift()
            return

        win = tk.Toplevel(self.root)
        win.title("Sign Up")
        win.transient(self.root)
        win.grab_set()
        self.signup_win = win

        tk.Label(win, text="Username").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        username_entry = tk.Entry(win)
        username_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(win, text="Email").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        email_entry = tk.Entry(win)
        email_entry.grid(row=1, column=1, padx=10, pady=10)

        tk.Label(win, text="Password").grid(row=2, column=0, padx=10, pady=10, sticky="w")
        password_entry = tk.Entry(win, show="*")
        password_entry.grid(row=2, column=1, padx=10, pady=10)

        def submit_signup():
            if validate_signup_details(
                username_entry.get(), email_entry.get(), password_entry.get()
            ):
                messagebox.showinfo("Success", "Sign-up successful!", parent=win)
                win.destroy()

        tk.Button(win, text="Sign Up", command=submit_signup).grid(
            row=3, column=1, padx=10, pady=10, sticky="e"
        )

    def validate_patient_details(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showerror("Input Error", "Please enter your name.")
            return False

        gender = self.gender_var.get()
        if not gender:
            messagebox.showerror("Input Error", "Please select your gender.")
            return False

        try:
            age = int(self.age_entry.get().strip())
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid age.")
            return False
        if age <= 0:
            messagebox.showerror("Input Error", "Please enter a valid age.")
            return False

        mobile = self.mobile_entry.get().strip()
        if not mobile.isdigit() or len(mobile) != 10:
            messagebox.showerror("Input Error", "Please enter a valid 10-digit mobile number.")
            return False

        blood_group = self.blood_group_var.get().strip()
        if not blood_group:
            messagebox.showerror("Input Error", "Please select your blood group.")
            return False

        try:
            weight = float(self.weight_entry.get().strip())
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid weight.")
            return False
        if not math.isfinite(weight) or weight <= 0:
            messagebox.showerror("Input Error", "Please enter a valid weight.")
            return False

        self.patient_info = {
            "name": name,
            "gender": gender,
            "age": age,
            "mobile": mobile,
            "blood_group": blood_group,
            "weight": weight,
        }
        return True

    def open_treatment_window(self):
        if not self.validate_patient_details():
            return

        if self.treatment_win is not None and self.treatment_win.winfo_exists():
            self.treatment_win.lift()
            return

        win = tk.Toplevel(self.root)
        win.title("TREATMENT DETAILS")
        win.transient(self.root)
        self.treatment_win = win

        tk.Label(win, text="DESCRIPTION").grid(row=0, column=0, padx=10, pady=8, sticky="w")
        description_entry = tk.Entry(win, width=45)
        description_entry.grid(row=0, column=1, padx=10, pady=8, sticky="ew")

        tk.Label(win, text="Choose the specialist").grid(row=1, column=0, padx=10, pady=8, sticky="w")
        specialist_var = tk.StringVar(master=win, value="")
        specialist_combo = ttk.Combobox(
            win, textvariable=specialist_var, values=SPECIALTIES, state="readonly", width=48
        )
        specialist_combo.grid(row=1, column=1, padx=10, pady=8, sticky="ew")

        tk.Label(win, text="Enter or Fetch Location").grid(row=2, column=0, padx=10, pady=8, sticky="w")
        location_entry = tk.Entry(win, width=45)
        location_entry.grid(row=2, column=1, padx=10, pady=8, sticky="ew")

        suggestion_listbox = tk.Listbox(win, height=5)
        suggestion_listbox.grid(row=3, column=1, padx=10, pady=4, sticky="ew")

        def update_suggestions(_event=None):
            typed_text = location_entry.get().strip().lower()
            suggestion_listbox.delete(0, tk.END)
            for city in CITIES:
                if not typed_text or typed_text in city.lower():
                    suggestion_listbox.insert(tk.END, city)

        def fill_location(_event=None):
            selection = suggestion_listbox.curselection()
            if not selection:
                return
            selected_city = suggestion_listbox.get(selection[0])
            location_entry.delete(0, tk.END)
            location_entry.insert(0, selected_city)
            suggestion_listbox.delete(0, tk.END)

        location_entry.bind("<KeyRelease>", update_suggestions)
        suggestion_listbox.bind("<Double-Button-1>", fill_location)
        update_suggestions()

        def fetch_location():
            if geocoder is None:
                messagebox.showerror(
                    "Geocoder Unavailable",
                    "The 'geocoder' package is not installed. Please type or select a city.",
                    parent=win,
                )
                return
            try:
                g = geocoder.ip("me")
                if g and getattr(g, "ok", False) and g.city:
                    parts = [p for p in (g.city, g.state, g.country) if p]
                    location_entry.delete(0, tk.END)
                    location_entry.insert(0, ", ".join(parts))
                    update_suggestions()
                else:
                    messagebox.showwarning(
                        "Location Not Found",
                        "Could not detect your city automatically. Please select a city from the list.",
                        parent=win,
                    )
            except Exception as exc:
                messagebox.showerror("Error", f"Unable to fetch location: {exc}", parent=win)

        tk.Button(win, text="Fetch Location", command=fetch_location).grid(
            row=4, column=1, padx=10, pady=6, sticky="w"
        )

        def go_to_doctor_details():
            specialist = specialist_var.get().strip()
            raw_location = location_entry.get().strip()
            description = description_entry.get().strip()

            if not specialist or not raw_location:
                messagebox.showerror(
                    "Invalid Input",
                    "Please select both a specialist and a valid location.",
                    parent=win,
                )
                return

            matched_city = resolve_city(raw_location)
            if not matched_city:
                messagebox.showerror(
                    "Invalid Location",
                    f"No doctors available in '{raw_location}'. Available cities: {', '.join(CITIES)}",
                    parent=win,
                )
                return

            self.open_doctor_window(specialist, matched_city, description)

        tk.Button(win, text="NEXT", command=go_to_doctor_details).grid(
            row=5, column=1, padx=10, pady=12, ipadx=20, ipady=6, sticky="e"
        )

    def open_doctor_window(self, specialist, location, description=""):
        if self.doctor_win is not None and self.doctor_win.winfo_exists():
            self.doctor_win.destroy()

        win = tk.Toplevel(self.root)
        win.title(f"DOCTOR DETAILS - {location}")
        win.transient(self.root)
        self.doctor_win = win

        doctors_map = DOCTOR_DATA.get(location, {}).get(specialist, {})
        doctor_names = list(doctors_map.keys())

        tk.Label(win, text="SELECT THE DOCTOR").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        doctor_var = tk.StringVar(master=win, value="")
        doctor_combo = ttk.Combobox(
            win,
            textvariable=doctor_var,
            values=doctor_names if doctor_names else ["No doctors available"],
            state="readonly",
            width=35,
        )
        doctor_combo.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        tk.Label(win, text="SELECT THE TIME SLOT").grid(row=1, column=0, padx=10, pady=10, sticky="nw")
        timeslot_var = tk.StringVar(master=win, value="")
        timeslot_frame = tk.Frame(win)
        timeslot_frame.grid(row=1, column=1, padx=10, pady=10, sticky="w")

        def clear_timeslots():
            for widget in timeslot_frame.winfo_children():
                widget.destroy()
            timeslot_var.set("")

        def load_timeslots(_event=None):
            clear_timeslots()
            selected_doctor = doctor_var.get()
            slots = doctors_map.get(selected_doctor, [])
            for slot in slots:
                tk.Radiobutton(
                    timeslot_frame,
                    text=slot,
                    variable=timeslot_var,
                    value=slot,
                ).pack(anchor="w")

        doctor_combo.bind("<<ComboboxSelected>>", load_timeslots)

        def submit_appointment():
            selected_doctor = doctor_var.get().strip()
            selected_time = timeslot_var.get().strip()
            if not doctor_names or selected_doctor not in doctors_map:
                messagebox.showerror("Input Error", "Please select a valid doctor.", parent=win)
                return
            if not selected_time:
                messagebox.showerror("Input Error", "Please select a time slot.", parent=win)
                return

            patient_name = self.patient_info.get("name", "Patient")
            details = (
                f"Appointment confirmed for {patient_name}!\n\n"
                f"City: {location}\n"
                f"Specialist: {specialist}\n"
                f"Doctor: {selected_doctor}\n"
                f"Time Slot: {selected_time}"
            )
            if description:
                details += f"\nDescription: {description}"

            messagebox.showinfo("Doctor's Appointment", details, parent=win)

        submit_btn = tk.Button(win, text="Submit", command=submit_appointment)
        submit_btn.grid(row=2, column=1, padx=10, pady=12, ipadx=15, ipady=6, sticky="e")
        if not doctor_names:
            submit_btn.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = DoctorAppointmentApp(root)
    root.mainloop()
