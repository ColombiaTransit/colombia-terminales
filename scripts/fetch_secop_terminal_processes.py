#!/usr/bin/env python3
"""Retrieve public SECOP process metadata; no attachments or supplier data."""
import csv
import json
import sys
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen

BASE = "https://www.datos.gov.co/resource/"
TERMINAL_TERMS = (
    "TERMINAL DE TRANSPORTE", "TERMINAL REGIONAL DE TRANSPORT",
    "CENTRAL DE TRANSPORT", "TERMINAL METROPOLITANA DE TRANSPORT",
    "TERMINAL TERRESTRE",
)
DESIGN_TERMS = (
    "PLANOS", "PLANIMETR", "LEVANTAMIENTO ARQUITECT",
    "DISEÑO ARQUITECT", "DISEÑOS ARQUITECT", "ESTUDIOS Y DISE",
    "DISEÑO Y CONSTRU", "DISEÑOS Y CONSTRU",
    "REVISIÓN Y AJUSTE DE ESTUDIOS", "REVISION Y AJUSTE DE ESTUDIOS",
)
II_FIELDS = (
    "id_del_proceso,referencia_del_proceso,entidad,"
    "fecha_de_publicacion_del,estado_del_procedimiento,urlproceso"
)
I_FIELDS = (
    "numero_de_constancia,numero_de_proceso,nombre_entidad,"
    "fecha_de_cargue_en_el_secop,estado_del_proceso,ruta_proceso_en_secop_i"
)
II_OBJECT = ("nombre_del_procedimiento", "descripci_n_del_procedimiento")


def terms(fields, words):
    return "(" + " OR ".join(
        f"upper({field}) like '%{word}%'" for field in fields for word in words
    ) + ")"


def fetch(dataset, select, where, key):
    """Page through results or fail explicitly rather than return partial data."""
    for offset in range(0, 100000, 1000):
        params = {
            "$select": select, "$where": where, "$order": key,
            "$limit": 1000, "$offset": offset,
        }
        url = BASE + dataset + ".json?" + urlencode(params)
        for attempt in range(3):
            try:
                request = Request(url, headers={"User-Agent": "ColombiaTransit public transport research"})
                with urlopen(request, timeout=70) as response:
                    rows = json.load(response)
                break
            except (OSError, ValueError):
                if attempt == 2:
                    raise
                time.sleep(2 ** attempt)
        yield from rows
        if len(rows) < 1000:
            return
    raise RuntimeError("Pagination cap reached; results incomplete")


def queries():
    yield ("II_general", "p6dx-8zbt", II_FIELDS,
           terms(("entidad",) + II_OBJECT, TERMINAL_TERMS + ("TERMINAL DE TRANSPORT",))
           + " AND " + terms(II_OBJECT, DESIGN_TERMS), "id_del_proceso")
    yield ("II_entity", "p6dx-8zbt", II_FIELDS,
           "entidad like '%TERMINAL%TRANSPORTE%' AND "
           "(nombre_del_procedimiento like '%DISEÑO%' OR nombre_del_procedimiento like '%PLANO%' "
           "OR descripci_n_del_procedimiento like '%PLANOS%')", "id_del_proceso")
    yield ("II_garagoa", "p6dx-8zbt", II_FIELDS,
           "upper(entidad) like '%GARAGOA%' AND "
           + terms(II_OBJECT, ("PLATAFORMA DE RODAMIENTO",)), "id_del_proceso")
    yield ("I_general", "f789-7hwg", I_FIELDS,
           terms(("nombre_entidad", "detalle_del_objeto_a_contratar"), TERMINAL_TERMS)
           + " AND " + terms(("detalle_del_objeto_a_contratar",), DESIGN_TERMS), "numero_de_constancia")


def main():
    records = {}
    for group, dataset, select, where, key in queries():
        count = 0
        for item in fetch(dataset, select, where, key):
            count += 1
            is_ii = key == "id_del_proceso"
            platform = "SECOP II" if is_ii else "SECOP I"
            ident = item[key]
            url = item.get("urlproceso" if is_ii else "ruta_proceso_en_secop_i", {})
            record = records.setdefault((platform, ident), {
                "platform": platform,
                "process_id": ident,
                "reference": item.get("referencia_del_proceso" if is_ii else "numero_de_proceso", ""),
                "entity": item.get("entidad" if is_ii else "nombre_entidad", ""),
                "publication_date": item.get("fecha_de_publicacion_del" if is_ii else "fecha_de_cargue_en_el_secop", "")[:10],
                "reported_state": item.get("estado_del_procedimiento" if is_ii else "estado_del_proceso", ""),
                "process_url": url.get("url", ""),
                "query_groups": [],
            })
            if group not in record["query_groups"]:
                record["query_groups"].append(group)
        print(f"{group}: {count} source rows", file=sys.stderr)
    writer = csv.DictWriter(sys.stdout, fieldnames=[
        "platform", "process_id", "reference", "entity", "publication_date",
        "reported_state", "process_url", "query_groups",
    ], quoting=csv.QUOTE_ALL, lineterminator="\n")
    writer.writeheader()
    for key in sorted(records):
        row = records[key]
        row["query_groups"] = ";".join(row["query_groups"])
        writer.writerow(row)


if __name__ == "__main__":
    main()
