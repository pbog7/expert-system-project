from experta import KnowledgeEngine, Rule, AND, OR, NOT, AS, TEST, MATCH
from facts.models import Engine, Vehicle, Symptom, Maintenance, ComparisonRequest, SpecRequest
from facts.specs import get_specs

class DieselRules(KnowledgeEngine):

    # --- SPECIFIC DATA HANDLER ---
    @Rule(AND(
        Engine(fuel='Diesel'),
        Vehicle(model=MATCH.m),
        SpecRequest(category=MATCH.c)
    ))
    def provide_diesel_specs(self, m, c):
        self.response += get_specs(m, c)

    @Rule(AND(
        Engine(code='N47'),
        Symptom(type='rattle', location='rear_engine', condition='cold_start')
    ))
    def n47_timing_chain_logic(self):
        self.response = ("### 🛠️ N47 Expert Diagnosis: Timing Chain\n"
                        "**Symptom:** 'Marbles in a tin can' rattle at the rear of the engine.\n"
                        "**Analysis:** The N47 (Pre-LCI) is notorious for timing chain stretch. Because it is rear-mounted, "
                        "repair is an engine-out job (~€1,00). If it snaps, the engine is totaled.")

    @Rule(AND(
        Engine(code='N47'),
        Vehicle(model=MATCH.m),
        NOT(Symptom()),
        NOT(ComparisonRequest()),
        NOT(Maintenance()),
        NOT(SpecRequest()) 
    ))
    def n47_general_info(self, m):
        self.response += ("### 💎 N47 Expert Overview (Pre-LCI Models)\n"
                        "**Reliability:** The weak spot of the n47 is the timing chain and the labor is not cheap because the chain is rear-mounted,\n"
                        "but otherwise it is a robust engine for its class. Keep in mind the timing chain issue is present on all N family engines and it costs €1,000+ to fix on 4 cylinders and €2,000+ on 6 cylinders.\n"
                        "**Note:** The 518d,520d and 525d (from 2011, while in 2010 and the n57 is used) use the N47, while the 530d and 535d use the N57 straight-six. The 4-cylinder N47 is easier to work on and cheaper to repair and consumes less fuel."
                        "The N57 is more powerful but has higher maintenance and fuel costs but the N47 provides a good balance between costs and performance in the 520d and the 525d, best to avoid the 518d because it may feel underpowered.")
        self.response += get_specs(m, 'all')   
    
    # --- B47 GENERAL OVERVIEW (LCI Models 2014+) ---
    @Rule(AND(
        Engine(code='B47'),
        Vehicle(model=MATCH.m),
        NOT(Symptom()),
        NOT(ComparisonRequest()),
        NOT(Maintenance()),
        NOT(SpecRequest()) 
    ))
    def b47_general_info(self, m):
        self.response += ("\n\n### 💎 B47 Expert Overview (LCI Models)\n"
                        "**Reliability:** The B47 is the 'refined' successor to the N47. BMW significantly redesigned the timing chain guides "
                        "and acoustic insulation, making it much quieter and less prone to chain failure. However, it introduces a complex AdBlue/SCR "
                        "system to meet Euro 6, which can be expensive to repair if the sensors or pump fail.\n"
                        "**Recall Alert:** The biggest weak point is the EGR Cooler, which is prone to internal leaks and burning through the intake manifold. "
                        "Ensure the 'EGR Technical Campaign' (Recall) has been performed by BMW.\n"
                        "**Note:** Found in the 2014+ Facelift (LCI) 518d and 520d. It offers 190hp in the 520d(vs N47's 184hp) and is the most logical choice "
                        "for a daily driver, balancing reliability with excellent fuel economy.")
        self.response += get_specs(m, 'all') 
        
    @Rule(AND(
        Engine(code='B47'),
        OR(Symptom(type='power_loss'), Symptom(type='rough_idle'))
    ))
    def b47_egr_clogging(self):
        self.response = ("### ⚠️ B47 Symptom: EGR / Intake Clogging\n"
                        "**Analysis:** To meet Euro 6, the B47 runs high EGR rates, leading to faster carbon soot buildup. "
                        "Hesitation or rough idle usually points to a sticking EGR valve or a choked intake manifold.")

    # --- THE 3.0L N57 FAMILY (530d, 535d, M550d) ---

    # --- N57 GENERAL OVERVIEW (6-Cylinder Diesel) ---
    @Rule(AND(
        Engine(code='N57'),
        Vehicle(model=MATCH.m),
        NOT(Symptom()),
        NOT(ComparisonRequest()),
        NOT(Maintenance()),
        NOT(SpecRequest()) 
    ))
    def n57_general_info(self):
        self.response += ("\n\n### 💎 N57 Expert Overview (3.0L Straight-Six)\n"
                        "**Reliability:** Generally considered 'bulletproof' for the bottom end, but it is not immune to issues. "
                        "The timing chain is still rear-mounted (like the N47), meaning replacement is an engine-out job costing €2,000+. "
                        "A specific weakness on high-mileage N57s (especially 535d/540d or tuned cars) is spun main bearings if oil intervals were too long (30k km).\n"
                        "**Performance vs Cost:** Used in the 530d, 535d, and M550d. The N57 transforms the F10, offering massive torque (540Nm+) "
                        "that makes the heavy chassis feel light. Expect ~1.5L-2.0L/100km higher fuel consumption than the N47/B47 and significantly "
                        "higher maintenance costs (more oil, larger brakes, premium taxes).")
        
    @Rule(AND(
        Engine(code='N57'),
        Symptom(type='knocking', location='bottom_end')
    ))
    def n57_family_bearing_warning(self):
        self.response = ("### 🚨 CRITICAL: N57 Main Bearing Failure (530d, 535d, M550d)\n"
                        "**Analysis:** The N57 family is prone to spinning main bearings due to long 30k km oil intervals. "
                        "**M550d Note:** Though it uses the N57S, it shares this weakness. The high torque (740Nm) "
                        "puts even more stress on the crankshaft.\n"
                        "**Action:** STOP driving if you hear rhythmic thumping. Rebuild is €5,000+.")

    @Rule(AND(
        Vehicle(model='M550d'),
        Symptom(type='power_loss', condition='under_load')
    ))
    def m550d_triple_turbo_logic(self):
        self.response = ("### 🚀 M550d Specialist: N57S Triple-Turbo Sequencing\n"
                        "**Analysis:** The M550d uses a unique triple-turbo setup on the N57 block. Power loss under "
                        "load is rarely a dead turbo; it's usually a failure in the vacuum control system managing "
                        "the sequencing. Check the red/blue vacuum lines—they become brittle from intense engine bay heat.")

    # --- UNIVERSAL DIESEL ISSUES  ---

    @Rule(AND(Engine(fuel='Diesel'), Symptom(type='power_loss'), Symptom(condition='short_trips')))
    def universal_dpf_logic(self):
        self.response = ("### 💨 Universal Diesel: DPF Clogging\n"
                        "**Analysis:** Modern diesels need highway speeds to 'regenerate'. Frequent short city trips "
                        "cause soot blockage in the DPF filter.\n"
                        "**Expert Advice:** Drive for 30 mins at highway speeds (2500+ RPM) to trigger a cleaning cycle.")

    @Rule(AND(Engine(fuel='Diesel'), Symptom(type='smoke', color='white'), Symptom(condition='cold_start')))
    def universal_glow_plugs(self):
        self.response = ("### ❄️ Universal Diesel: Glow Plugs\n"
                        "**Analysis:** White smoke and rough starting in the cold indicate unburnt fuel. This is usually "
                        "failing glow plugs or a faulty control module—a standard wear item on all F10 diesels.")

    @Rule(AND(Engine(fuel='Diesel'), Symptom(type='smoke', color='black')))
    def universal_injectors(self):
        self.response = ("### 💉 Universal Diesel: Injector Wear\n"
                        "**Analysis:** Black smoke under acceleration suggests the injectors are 'leaking' or not "
                        "atomizing fuel correctly. This leads to poor combustion and carbon buildup.")

    @Rule(AND(
        Engine(fuel='Diesel'),
        Vehicle(mileage=MATCH.m),
        # CONSTRAINT: Only fire if no symptom exists (general check) 
        # OR if the symptom is actually related to carbon buildup (Engine issues).
        # This prevents it from firing when talking about Transmission/Brakes.
        OR(
            NOT(Symptom()),  
            Symptom(type='power_loss'),
            Symptom(type='rough_idle'),
            Symptom(type='smoke'),
            Symptom(type='jerking') # Sometimes engine stutter feels like jerking
        )
    ), TEST(lambda m: m > 150000))
    def diesel_carbon_buildup(self, m):
        # We use += to append, just in case multiple valid rules fire
        self.response += ("\n\n### 🪨 Master Tech Note: Carbon Buildup\n"
                          "**Analysis:** At >150k km, the intake ports are likely 30% restricted by soot. "
                          "**Walnut Blasting** the intake valves will restore original MPG and throttle response.")
    # ---  ENGINE COMPARISONS ---

    @Rule(ComparisonRequest(engines=['N47', 'N57']))
    def compare_diesel_repair(self):
        self.response = ("### 🥊 N47 vs N57: Repair Comparison\n"
                        "* **Labor:** N47 chain repair (~€1000) is cheaper than N57 (~€2000+) because the 4-cylinder "
                        "engine is easier to extract than the heavy straight-six and the parts are cheaper for the 4 cylinder.\n"
                        "* **Risk:** N47 fails at the chain. N57 failure often starts at the bearings, which can "
                        "snap the crankshaft, making the N57 a higher financial risk at high mileage.")

    @Rule(ComparisonRequest(engines=['N47', 'B47']))
    def compare_diesel_gen(self):
        self.response = ("### 🥊 N47 (Pre-LCI) vs B47 (LCI)\n"
                        "The B47 is the superior engine in terms of noise and chain reliability. However, "
                        "the N47 is mechanically simpler (no complex Euro 6 EGR cooling circuits and no SCR system that uses adblue).")