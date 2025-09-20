import requests
import json
import os

BASE_URL = "http://hapi.fhir.org/baseR4"   # podés cambiarlo por tu servidor
COUNT = 200                                # recursos por página
OUTFILE = "./data/MedicationKnowledge"     # prefijo de salida

def main():
    os.makedirs(os.path.dirname(OUTFILE), exist_ok=True)  # crea carpeta si no existe
    next_url = f"{BASE_URL}/MedicationKnowledge?_count={COUNT}&_pretty=false"
    total = 0
    page = 1

    while next_url:
        print(f"Descargando página {page}: {next_url}")
        resp = requests.get(next_url, headers={"Accept-Encoding": "gzip"})
        resp.raise_for_status()
        bundle = resp.json()

        # archivo para esta página
        filename = f"{OUTFILE}_{page}.ndjson"
        with open(filename, "w", encoding="utf-8") as f:
            entries = bundle.get("entry", [])
            for e in entries:
                resource = e.get("resource")
                if resource:
                    f.write(json.dumps(resource, ensure_ascii=False) + "\n")
                    total += 1

        print(f"Guardados {len(entries)} recursos en {filename} (total acumulado: {total})")

        # buscar el link "next"
        next_url = ""
        for link in bundle.get("link", []):
            if link.get("relation") == "next":
                next_url = link.get("url")
                break

        page += 1

    print(f"✅ Descarga completa. Guardados {total} recursos en {page-1} archivos.")

if __name__ == "__main__":
    main()
