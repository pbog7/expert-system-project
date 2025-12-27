from tests.common import run_ambiguity_test, run_diagnostic_test



def run():
    run_ambiguity_test("I have a BMW 520 with issues")
    run_ambiguity_test("530 engine noise")
    
    # Should PASS (Valid models - just verifying they don't crash)
    # Re-using your standard test function for these positive checks
    run_diagnostic_test(
        "Validation: Valid Model 520d", 
        "I have a 2012 520d", 
        "n47" 
    )
    # N47 (Pre-LCI)
    run_diagnostic_test(
        "N47 Timing Chain", 
        "I have a 2012 520d with a rattle from the rear", 
        "timing chain"
    )

    # B47 (LCI)
    run_diagnostic_test(
        "B47 General Info (LCI Detection)", 
        "I have a 2015 520d", 
        "b47"
    )
    run_diagnostic_test(
        "B47 EGR Clogging", 
        "2015 520d has rough idle and power loss", 
        "intake clogging"
    )

    # N57 (6-Cylinder Diesel)
    run_diagnostic_test(
        "N57 Main Bearings", 
        "530d knocking from the bottom end", 
        "spinning main bearings"
    )
    run_diagnostic_test(
        "M550d Triple Turbo", 
        "M550d power loss under load", 
        "vacuum control system"
    )

    # Universal Diesel Issues
    run_diagnostic_test(
        "Diesel DPF Clogging", 
        "Diesel car losing power on short trips", 
        "dpf clogging"
    )
    run_diagnostic_test(
        "Diesel Glow Plugs", 
        "520d white smoke on cold start", 
        "glow plugs"
    )
    run_diagnostic_test(
        "Diesel Injectors", 
        "530d black smoke acceleration", 
        "injector wear"
    )
    run_diagnostic_test(
        "Diesel Carbon Buildup (High Mileage)", 
        "I have a high mileage 535d with arround 200,000 km", 
        "walnut blasting",
        override_mileage=180000
    )

    run_diagnostic_test(
        "Specs: 530d Horsepower", 
        "What is the horsepower of the 530d?", 
        "🐎 **Power (530d):**"
    )