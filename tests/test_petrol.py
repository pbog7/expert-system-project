from tests.common import run_diagnostic_test    
def run():    
    # N20 (4-Cylinder)
    run_diagnostic_test(
        "N20 Timing Chain Guides", 
        "528i rattle on cold start", 
        "plastic timing chain"
    )
    # N20 
    run_diagnostic_test(
        "N20 General Info", 
        "I have a 2014 520i", 
        "n20"
    )
    # N55 
    run_diagnostic_test(
        "N55 General Info", 
        "I have a 2012 535i", 
        "n55"
    )
    # N63 
    run_diagnostic_test(
        "N63 General Info", 
        "I have a 2012 550i", 
        "n63"
    )
    # N52 (Naturally Aspirated)
    run_diagnostic_test(
        "N52 Reliability Check", 
        "How reliable is the N52?", 
        "bulletproof"
    )

    # N55 (Turbo 6-Cylinder)
    run_diagnostic_test(
        "N55 Oil Leak (OFHG)", 
        "535i oil leak at the front", 
        "oil filter housing"
    )

    # N63 (V8)
    run_diagnostic_test(
        "N63 Valve Stem Seals", 
        "550i blue smoke after idle", 
        "valve stem seals"
    )

    # S63 (M5)
    run_diagnostic_test(
        "M5 Rod Bearings", 
        "M5 knocking noise", 
        "rod bearing"
    )

    # High Mileage Petrol
    run_diagnostic_test(
        "Petrol Cooling System", 
        "535i common problems", 
        "cooling system",
        override_mileage=160000
    )
