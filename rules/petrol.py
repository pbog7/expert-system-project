from experta import KnowledgeEngine, Rule, AND, OR, AS, MATCH, TEST, NOT
from facts.models import Engine, Vehicle, Symptom, Maintenance, ComparisonRequest, SpecRequest
from facts.specs import get_specs

class PetrolRules(KnowledgeEngine):

    # --- SPECIFIC DATA HANDLER ---
    
    @Rule(AND(
        Engine(fuel='Petrol'),
        Vehicle(model=MATCH.m),
        SpecRequest(category=MATCH.c)
    ))
    def provide_petrol_specs(self, m, c):
        self.response += get_specs(m, c)

    # ---  THE 4-CYLINDER: N20 (520i/528i) ---

    @Rule(AND(
        Engine(code='N20'),
        Symptom(type='rattle', condition='cold_start')
    ))
    def n20_timing_chain_logic(self):
        self.response = ("### 🛠️ N20 Expert Diagnosis: Timing Chain Guides\n"
                        "**Model:** 520i, 528i (2011-2015).\n"
                        "**Analysis:** The plastic timing chain guides are the primary weakness. A high-pitched whine or "
                        "rattle indicates the plastic is breaking. Debris can clog the oil pickup, causing oil starvation.\n"
                        "**Cost:** €1,800-€2,200 for preventative replacement. If it fails, the engine is totaled.")
    # --- 1. THE 4-CYLINDER: N20 (520i, 528i) ---
    @Rule(AND(
        Engine(code='N20'),
        Vehicle(model=MATCH.m),
        NOT(Symptom()),
        NOT(ComparisonRequest()),
        NOT(Maintenance()),
        NOT(SpecRequest())
    ))
    def n20_general_info(self, m):
        self.response += ("\n\n### 💎 N20 Expert Overview (2.0L Turbo)\n"
                        "**Reliability Analysis:** While the **Timing Chain Guide** (pre-2015) is the headline failure, the N20 has other specific characteristics:\n"
                        "* **Injectors:** Unlike the N53, the N20 uses **Solenoid** injectors (~€150 each). They are robust and far cheaper than the fragile Piezo injectors of the 6-cylinder era.\n"
                        "* **Oil Pump Chain:** The chain driving the oil pump module often fails alongside the timing chain. Both must be replaced together.\n"
                        "* **Turbo Wastegate:** The linkage on the turbo wastegate wears out, causing a distinct 'rattle' when letting off the gas and eventual boost pressure errors.\n"
                        "**Verdict:** A punchy and efficient engine. If buying a pre-2015 model, budget €1,500+ for the 'Timing & Oil Pump Chain' service to sleep soundly.")
        self.response += get_specs(m, 'all')

    # --- THE STRAIGHT-SIXES: N52/N53 (Early 523i/528i/530i) & N55 (535i) ---

    @Rule(AND(
        OR(Engine(code='N52'), Engine(code='N53')),
        Vehicle(model=MATCH.m),
        NOT(Symptom()),
        NOT(ComparisonRequest()),
        NOT(Maintenance()),
        NOT(SpecRequest())
    ))
    def n52_n53_general_info(self, m):
        self.response += ("\n\n### 💎 N52/N53 Expert Overview (Naturally Aspirated Inline-6)\n"
                        "**Reliability:** The last of the classic non-turbo BMW sixes. \n"
                        "* **N52 (Port Injection):** Extremely reliable. Watch for water pump failures (~100k km) and oil leaks (OFHG).\n"
                        "* **N53 (Direct Injection):** Uses **Piezo Injectors** which are a major financial risk. Genuine 'Index 11' injectors now cost **€500-€600 EACH**. A full set replacement can exceed €3,500.\n"
                        "**Verdict:** The N52 is arguably the most reliable engine in the entire F10 chassis. The N53 is efficient but can be a financial nightmare due to injector costs.")
        self.response += get_specs(m, 'all')

    @Rule(Engine(code='N52'),
          NOT(Symptom()))
    def n52_reliability(self):
        self.response = ("### 💎 N52 Expert Overview: The Reliable Choice\n"
                        "**Model:** Early F10 523i/528i/530i (Non-Turbo).\n"
                        "**Analysis:** This is arguably the most reliable F10 engine. No turbos and no direct injection (mostly). "
                        "Common issues: Electric water pump failure (~120k km) and Vanos solenoids.\n"
                        "**Pros/Cons:** +Bulletproof, -Lower torque than turbo models.")

    @Rule(AND(
        Engine(code='N55'),
        Symptom(type='oil_leak', location='front_engine')
    ))
    def n55_ofhg_danger(self):
        self.response = ("### 🚨 N55 Critical Alert: Oil Filter Housing Gasket (OFHG)\n"
                        "**Model:** 535i.\n"
                        "**Analysis:** Oil leaks onto the serpentine belt. If the belt slips, it gets sucked through the "
                        "front crank seal and into the engine. This kills the engine instantly.\n"
                        "**Action:** Fix immediately (€300-€500). Upgrade to an aluminum **Charge Pipe** at the same time.")
    @Rule(AND(
        Engine(code='N55'),
        Vehicle(model=MATCH.m),
        NOT(Symptom()),
        NOT(ComparisonRequest()),
        NOT(Maintenance()),
        NOT(SpecRequest())
    ))
    def n55_general_info(self, m):
        self.response += ("\n\n### 💎 N55 Expert Overview (3.0L Single-Turbo)\n"
                        "**Reliability Analysis:** The N55 is the 'sweet spot' of the lineup, but it has specific failures you must preventatively address:\n"
                        "* **Charge Pipe Failure:** The factory plastic charge pipe (connecting the intercooler to the engine) is extremely brittle. It **will crack** at the throttle body flange, usually during acceleration, causing an instant 'Limp Mode' and loss of boost. **Action:** Replace it with an aftermarket aluminium pipe (~€200) *before* it leaves you stranded.\n"
                        "* **Valvetronic System:** The 'Eccentric Shaft' that controls valve lift can wear out, or the servomotor can fail. Symptoms include a clicking noise on unlock, rough idle, or a 'no-start' condition. This is a complex repair (€2,000+).\n"
                        "* **The 'Belt Shredder' Leak:** If the Oil Filter Housing Gasket (OFHG) leaks, oil drips onto the serpentine belt. The belt can slip off, get shredded, and be **sucked into the front crank seal**, destroying the engine. If you see oil near the filter housing, fix it *immediately*.\n"
                        "**Verdict:** A fantastic engine if you replace the charge pipe and watch for oil leaks. It is miles more reliable than the V8 N63.")
        self.response += get_specs(m, 'all')

    # --- THE V8s: N63 (550i) & S63 (M5) ---

    @Rule(AND(
        Engine(code='N63'),
        Symptom(type='smoke', color='blue')
    ))
    def n63_valve_stem_seals(self):
        self.response = ("### 🔥 N63 'Hot V' Heat Issues\n"
                        "**Model:** 550i.\n"
                        "**Symptom:** Blue smoke after idling for 5 minutes.\n"
                        "**Analysis:** The turbos are in the 'V' of the engine. The intense heat cooks the valve stem seals. "
                        "Repair requires special tools and is extremely labor-intensive (~€3,500+).\n"
                        "**Cons:** Massive oil consumption and brittle plastic coolant lines.")

    @Rule(AND(
        Vehicle(model='M5'),
        OR(Symptom(type='knocking'))
    ))
    def s63_m5_rod_bearings(self):
        self.response = ("### 🏎️ M5 (S63) Specialist: Rod Bearings\n"
                        "**Analysis:** Like many M engines, rod bearing wear is a reality. High-mileage units (>100k km) "
                        "should replace them as preventative maintenance. \n"
                        "**Cost:** €2,000-€2,500. Ignoring a 'knock' on an S63 will lead to a €15k-€20k engine rebuild.")

    # --- HIGH MILEAGE & RELIABILITY ---

    @Rule(AND(
        Engine(fuel='Petrol'),
        Vehicle(mileage=MATCH.m)
    ), TEST(lambda m: m > 150000))
    def petrol_cooling_system(self):
        self.response = ("### ❄️ High Mileage Petrol: Cooling System\n"
                        "**Analysis:** At >150k km, BMW plastic cooling components (expansion tank, radiator, hoses) "
                        "become brittle and fail. A sudden overheat is the #1 cause of head gasket failure in petrol F10s.")
    # --- 4. THE V8: N63 (550i) ---
    @Rule(AND(
        Engine(code='N63'),
        Vehicle(model=MATCH.m),
        NOT(Symptom()),
        NOT(ComparisonRequest()),
        NOT(Maintenance()),
        NOT(SpecRequest())
    ))
    def n63_general_info(self, m):
        self.response += ("\n\n### ⚠️ N63 Expert Overview (4.4L Twin-Turbo V8)\n"
                        "**Reliability Analysis:** This is the most maintenance-heavy engine in the lineup. "
                        "Do not buy this car without a massive repair fund.\n"
                        "* **Pre-LCI (2010-2013):** A financial disaster. Uses **Piezo Injectors** and has soft valve stem seals that fail early (smoking). Timing chains stretch. AVOID unless the engine was replaced by BMW recently.\n"
                        "* **LCI (2014+ N63TU):** Better, but **NOT** 'reliable.' While it switched to robust Solenoid injectors and better chains, it still suffers from the **'Hot-V' design flaw**. The turbos sit inside the engine V, cooking all nearby rubber/plastic.\n"
                        "   * **Turbo Coolant Lines:** Guaranteed to rot and leak due to heat.\n"
                        "   * **Oil Consumption:** Improved over the Pre-LCI, but still consumes oil at high mileage.\n"
                        "**Verdict:** The N63TU is 'less bad' than the original, but it is not a Toyota. Expect to replace coolant lines, valley pans, and possibly valve stem seals eventually. Only buy if you can afford €2k-€3k/year in maintenance.")
        self.response += get_specs(m, 'all')

    @Rule(AND(
        Engine(code='S63'),
        Vehicle(model=MATCH.m),
        NOT(Symptom()),
        NOT(ComparisonRequest()),
        NOT(Maintenance()),
        NOT(SpecRequest())
    ))
    def s63_general_info(self, m):
        self.response += ("\n\n### 🏎️ S63 Expert Overview (M5)\n"
                        "**Reliability Analysis:** A high-performance thoroughbred that demands an 'M-Tax' on maintenance.\n"
                        "* **Injectors:** The S63 uses high-flow **Piezo Injectors**. Like the N53, these are expensive (€400-€600 each) and a stuck-open injector can hydro-lock and destroy the engine instantly.\n"
                        "* **Rod Bearings:** A known wear item. It is highly recommended to replace them preventatively at ~100k-120k km (€2,500 job).\n"
                        "**Verdict:** The ultimate F10. Just remember: buying the car is the cheap part. Keep €5k in a 'maintenance fund' for injectors and bearings.")
        self.response += get_specs(m, 'all')

    # ---  COMPARISONS ---

    @Rule(ComparisonRequest(engines=['N20', 'N55']))
    def compare_4_vs_6_petrol(self):
        self.response = ("### 🥊 528i (N20) vs 535i (N55)\n"
                        "* **Reliability:** The N55 (6-cyl) is actually the safer buy long-term if you fix the gaskets. "
                        "The N20 (4-cyl) timing chain issue is more catastrophic.\n"
                        "* **Cons:** N55 is harder to work on; N20 is much easier to access.")

    @Rule(ComparisonRequest(engines=['N55', 'N63']))
    def compare_6_vs_8_petrol(self):
        self.response = ("### 🥊 535i (N55) vs 550i (N63)\n"
                        "**Verdict:** Unless you need V8 sound, **buy the 535i**. The N63 is a maintenance nightmare "
                        "due to 'Hot V' heat. The N55 is the sweet spot of the entire F10 petrol range.")

    @Rule(ComparisonRequest(engines=['N52', 'N53']))
    def compare_n52_n53(self):
        self.response = ("### 🥊 N52 vs N53 (Early 5 Series)\n"
                        "* **N52:** Port injection, incredibly reliable, lower MPG.\n"
                        "* **N53:** Direct injection, prone to High Pressure Fuel Pump (HPFP) and Injector failures, "
                        "better MPG but much higher repair bills.")