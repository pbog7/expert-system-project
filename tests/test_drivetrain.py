from tests.common import run_diagnostic_test

def run():
    # ZF8HP Automatic
    run_diagnostic_test(
        "ZF8HP Service Interval", 
        "Automatic transmission jerking when shifting", 
        "lifeguard 8",
        override_mileage=110000
    )
    run_diagnostic_test(
        "ZF8HP High Mileage Wear", 
        "Automatic transmission slipping", 
        "clutch packs",
        override_mileage=210000
    )

    # Manual Transmission
    run_diagnostic_test(
        "Manual DMF Failure", 
        "Manual 520d vibration at idle", 
        "dual mass flywheel"
    )

    # xDrive System
    run_diagnostic_test(
        "xDrive Transfer Case", 
        "xDrive jerking under load", 
        "tire circumference"
    )
    run_diagnostic_test(
        "xDrive CV Axles", 
        "xDrive vibration from front axle", 
        "cv boots",
        override_mileage=130000
    )

    # Propshaft
    run_diagnostic_test(
        "Guibo / Flex Disc", 
        "Clunking from center chassis", 
        "flex disc",
        override_mileage=160000
    )

    # Maintenance Logic
    run_diagnostic_test(
        "Lifetime Fluid Warning", 
        "When should I change drivetrain fluids", 
        "danger zone",
        override_mileage=190000
    )