import csv
import sys
from collections import defaultdict

produtos = defaultdict(set)
unicas = set()
linhas = 0
with open(sys.argv[1], encoding="utf-8-sig", newline="") as arquivo:
    for item in csv.DictReader(arquivo):
        if item["vulnerability.severity"].strip().lower() == "critical":
            linhas += 1
            cve = item["vulnerability.id"].strip().upper()
            if cve:
                unicas.add(cve)
                produtos[item["package.name"]].add(cve)
print("Registros críticos", linhas, "CVEs distintas", len(unicas))
for produto, ids in produtos.items():
    print(produto, len(ids))
