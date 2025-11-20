from Pontellini_002 import estrai_nominativi

def main():
    # Test di casi per attivare tutte le priorità
    test_inputs = ["ciao", "Mar", "abc"]

    for input_str in test_inputs:
        print(f"Input: {input_str}")
        risultati = estrai_nominativi(input_str)
        for risultato in risultati:
            print(f" - {risultato}")
        print()

if __name__ == "__main__":
    main()