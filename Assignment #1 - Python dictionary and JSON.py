Author: Topi Salokannas
import json
import os
FILE_NAME = "sanakirja.json"

DEFAULT_SANAKIRJA = {
    "jääkiekko": "ice hockey",
    "maalivahti": "goalkeeper",
    "hattutemppu": "hat trick"
}


def load_sanakirja():
    """Lataa sanakirjan JSON-tiedostosta."""
    if not os.path.exists(FILE_NAME):
        print("Sanakirjatiedostoa ei löytynyt. Käytetään oletussanakirjaa.")
        return DEFAULT_SANAKIRJA.copy()

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

            if isinstance(data, dict):
                print("Sanakirja ladattiin onnistuneesti.")
                return data

            print("Virheellinen tiedostomuoto. Käytetään oletussanakirjaa.")
            return DEFAULT_SANAKIRJA.copy()

    except (json.JSONDecodeError, OSError) as error:
        print(f"Virhe sanakirjan latauksessa: {error}")
        print("Käytetään oletussanakirjaa.")
        return DEFAULT_SANAKIRJA.copy()


def save_sanakirja(sanakirja):
    """Tallentaa sanakirjan JSON-tiedostoon."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(sanakirja, file, ensure_ascii=False, indent=4)

        print("Sanakirja tallennettiin onnistuneesti.")

    except OSError as error:
        print(f"Virhe sanakirjan tallennuksessa: {error}")


def main():
    """Pääohjelma."""
    sanakirja = load_sanakirja()

    print("\nYksinkertainen sanakirjasovellus")
    print("Poistu painamalla Enter ilman tekstiä.\n")

    while True:
        sana = input("Anna sana: ").strip().lower()

        if sana == "":
            break

        if sana in sanakirja:
            print(f"Käännös: {sanakirja[sana]}\n")
        else:
            print("Sanaa ei löytynyt. Anna selitys tai käännös.")

            selitys = input("Selitys: ").strip()

            if selitys == "":
                print("Tyhjä selitys. Sanaa ei lisätty.\n")
            else:
                sanakirja[sana] = selitys
                print("Sana lisättiin onnistuneesti.\n")

    save_sanakirja(sanakirja)
    print("Ohjelma suljettiin.")


if __name__ == "__main__":
    main()



     
        
