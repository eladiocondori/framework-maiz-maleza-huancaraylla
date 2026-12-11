"""Verifica la integridad de una copia autorizada de DATASET_PARCELA_1_556."""

import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify(dataset, protocol):
    with (dataset / "manifiesto.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))

    splits = protocol["splits"]
    require(Counter(row["particion"] for row in rows) ==
            Counter({name: count["images"] for name, count in splits.items()}),
            "El manifiesto no tiene las particiones esperadas.")
    require(len({row["sha256"] for row in rows}) == len(rows),
            "Se detectaron huellas repetidas en el manifiesto.")

    for split, expected in splits.items():
        cohort = {
            Path(row["imagen"]).name: row
            for row in rows if row["particion"] == split
        }
        coco = json.loads((dataset / "annotations" / f"instances_{split}.json")
                          .read_text(encoding="utf-8-sig"))
        require(set(cohort) == {img["file_name"] for img in coco["images"]}
                and len(cohort) == len(coco["images"]) == expected["images"],
                f"{split}: imágenes del manifiesto y COCO no coinciden.")
        counts = Counter((item["image_id"], item["category_id"]) for item in coco["annotations"])
        totals = Counter()
        for item in coco["images"]:
            name = item["file_name"]
            row = cohort[name]
            image = dataset / "images" / split / name
            require((dataset / row["imagen"]).resolve() == image.resolve(),
                    f"{name}: ruta incorrecta en el manifiesto.")
            require(hashlib.sha256(image.read_bytes()).hexdigest() == row["sha256"],
                    f"{name}: SHA-256 distinto.")
            label = dataset / "labels" / split / Path(name).with_suffix(".txt")
            yolo = Counter(int(line.split()[0])
                           for line in label.read_text(encoding="utf-8").splitlines()
                           if line.strip())
            require(set(yolo) <= {0, 1}, f"{name}: clase YOLO fuera de catálogo.")
            for idx, key in enumerate(protocol["classes"]):
                require(yolo[idx] == counts[item["id"], idx + 1] == int(row[key]),
                        f"{name}: discrepancia en la clase {key}.")
                totals[key] += yolo[idx]
        require(sum(totals.values()) == len(coco["annotations"]) and
                all(totals[key] == expected[key] for key in protocol["classes"]),
                f"{split}: los conteos no coinciden con el protocolo.")
        print(f"{split}: {len(cohort)} imágenes, {sum(totals.values())} cajas")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    dataset = parser.parse_args().dataset
    cfg = Path(__file__).resolve().parents[1] / "configs" / "protocolo.json"
    verify(dataset, json.loads(cfg.read_text(encoding="utf-8")))


if __name__ == "__main__":
    main()
