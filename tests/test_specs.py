from tests.common import run_diagnostic_test

def run():
    run_diagnostic_test(
        "Specs: 530d Horsepower", 
        "What is the horsepower of the 530d?", 
        "🐎 **Power (530d):**"
    )
    run_diagnostic_test(
        "Specs: 530i Horsepower", 
        "What is the horsepower of the 530i?", 
        "🐎 **Power (530i):**"
    )
    run_diagnostic_test(
        "Specs: 535d acceleration", 
        "What is the 0-100 of the 535d?", 
        "0-100 km/h (535d)"
    )
    run_diagnostic_test(
        "Specs: f10 dimensions", 
        "What are the dimensions of the F10 5 Series ?", 
        "dimensions"
    )
    run_diagnostic_test(
        "Specs: Wheel and tire sizes", 
        "What size wheels and tires can I use on my 530d ?", 
        "Wheel and Tire Sizes"
    )
    
    run_diagnostic_test(
        "Specs: 530d fuel economy", 
        "How much fuel does the 530d use ?", 
        "**Fuel Economy (530d):**"
    )
 