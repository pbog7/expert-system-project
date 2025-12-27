from experta import KnowledgeEngine, Rule, AND, OR, AS, TEST, MATCH
from facts.models import Vehicle, Transmission, Symptom, Drivetrain, Maintenance

class DrivetrainRules(KnowledgeEngine):

  # --- 1. ZF8HP AUTOMATIC TRANSMISSION LOGIC ---

    @Rule(AND(
        # MATCH mileage into variable 'm'
        Vehicle(transmission_type='Automatic', mileage=MATCH.m),
        Symptom(type='jerkiness', condition='gear_change')
    ), TEST(lambda m: m > 100000))  # Explicit Python check > 100k
    def zf8hp_service_needed(self, m):
        self.response += ("\n\n### ⚙️ ZF8HP Automatic: Service Required\n"
                        "**Analysis:** BMW claims this gearbox is 'Sealed for Life,' but the manufacturer (ZF) "
                        "recommends a fluid and filter change every 80k-120k km.\n"
                        "**Symptom:** Jerkiness or 'hunting' for gears at >100k km indicates old, sheared oil. "
                        "**Action:** Perform a pan/filter and fluid service. Use only ZF Lifeguard 8 fluid.")

    @Rule(AND(
        Vehicle(transmission_type='Automatic', mileage=MATCH.m),
        Symptom(type='slipping')
    ), TEST(lambda m: m > 200000))
    def zf8hp_high_mileage_wear(self, m):
        self.response += ("\n\n### ⚠️ ZF8HP: High Mileage Wear\n"
                        "**Analysis:** At >200k km, slipping between shifts can indicate worn clutch packs or "
                        "failing Mechatronic solenoids. \n"
                        "**Expert Note:** Check the 'Adaptation Values' via a scan tool. If the pressure values are high, "
                        "the gearbox internals are reaching their end-of-life.")

    # --- 2. MANUAL TRANSMISSION (DMF) LOGIC ---

    @Rule(AND(
        Vehicle(transmission_type='Manual'),
        Symptom(type='vibration', condition='idle')
    ))
    def manual_dmf_failure(self):
        self.response = ("### ⚙️ Manual: Dual Mass Flywheel (DMF)\n"
                        "**Symptom:** Vibration at idle that disappears when the clutch is pressed.\n"
                        "**Analysis:** Common on high-torque diesel F10s. The springs inside the DMF lose their "
                        "damping ability. \n"
                        "**Action:** Replace the DMF along with the clutch kit. Ignoring this can lead to "
                        "crankshaft damage due to excessive vibrations.")

    # --- 3. xDRIVE (AWD) LOGIC ---

    @Rule(AND(
        Vehicle(drivetrain='xDrive'),
        Symptom(type='jerking', condition='under_load')
    ))
    def xdrive_transfer_case_strain(self):
        self.response = ("### 🏎️ xDrive: Transfer Case Strain\n"
                        "**Symptom:** Small 'stutters' or jerks during moderate acceleration.\n"
                        "**Critical Analysis:** The xDrive transfer case (ATC35L) is extremely sensitive to tire circumference. "
                        "Even a 2mm tread depth difference between front and rear can cause this.\n"
                        "**Action:** Ensure all tires are the same brand, star-rated (★), and have equal tread.")

    @Rule(AND(
        Vehicle(drivetrain='xDrive', mileage=MATCH.m),
        Symptom(type='vibration', location='front_axle')
    ), TEST(lambda m: m > 120000))
    def xdrive_cv_axle(self, m):
        self.response += ("\n\n### 🛠️ xDrive: Front CV Axles\n"
                        "**Analysis:** F10 xDrive models frequently suffer from torn front CV boots. Once the grease "
                        "leaks out, the joint wears rapidly, causing vibration under load.\n"
                        "**Action:** Inspect boots for leaks. If vibrating, the entire front axle usually needs replacement.")
        
    # --- 4. GENERAL DRIVETRAIN (RWD/All) ---

    @Rule(AND(
        Symptom(type='clunking', location='center_chassis'),
        Vehicle(mileage=MATCH.m)
    ), TEST(lambda m: m > 150000))
    def prop_shaft_guibo(self, m):
        self.response += ("\n\n### 🔩 Propshaft: Guibo (Flex Disc)\n"
                        "**Symptom:** Clunking when shifting from Park to Drive or during gear changes.\n"
                        "**Analysis:** The rubber flex discs (Guibos) on the driveshaft crack over time. "
                        "At >150k km, they are a safety item. If they disintegrate, the driveshaft can cause massive damage.")

    # --- 5. MAINTENANCE FACTORY ---

    @Rule(AND(
        Vehicle(mileage=MATCH.m),
        Maintenance(fluid_service=False)
    ), TEST(lambda m: m > 180000))
    def lifetime_fluid_warning(self, m):
        self.response += ("\n\n### 📢 Master Tech Maintenance Alert\n"
                        "**Status:** High Mileage (>180k km) with no recorded drivetrain service.\n"
                        "**Recommendation:** You are in the 'danger zone' for the differential and transfer case. "
                        "Change the oil in the Front Diff, Rear Diff, and Transfer Case immediately to prevent mechanical seizure.")