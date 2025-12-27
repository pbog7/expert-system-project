from tests.common import run_diagnostic_test

def run():
    run_diagnostic_test(
        "Compare N47 vs N57", 
        "Compare N47 vs N57", 
        "repair comparison"
    )
    run_diagnostic_test(
        "Compare N20 vs N55", 
        "Compare N20 vs N55", 
        "safer buy"
    )
    run_diagnostic_test(
        "Compare N55 vs N63", 
        "Compare N55 vs N63", 
        "maintenance nightmare"
    )
    run_diagnostic_test(
        "Compare N52 vs N53", 
        "Compare N52 vs N53", 
        "direct injection"
    )