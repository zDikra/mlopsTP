import argparse
import concurrent.futures
import statistics
import time

import requests

TRANSACTION = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}


def envoyer(url):
    debut = time.perf_counter()

    try:
        r = requests.post(url, json=TRANSACTION, timeout=30)
        return r.status_code, (time.perf_counter() - debut) * 1000
    except requests.RequestException:
        return 0, (time.perf_counter() - debut) * 1000


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url")
    parser.add_argument("--n", type=int, default=200)
    parser.add_argument("--concurrence", type=int, default=1)
    args = parser.parse_args()

    debut = time.perf_counter()

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=args.concurrence
    ) as executor:
        resultats = list(executor.map(envoyer, [args.url] * args.n))

    duree = time.perf_counter() - debut
    latences = [ms for _, ms in resultats]
    succes = sum(code == 200 for code, _ in resultats)

    print(f"Requetes : {args.n}")
    print(f"Succes HTTP 200 : {succes}/{args.n}")
    print(f"Duree totale : {duree:.2f} s")
    print(f"Debit : {args.n / duree:.2f} req/s")
    print(f"Latence mediane : {statistics.median(latences):.2f} ms")
    print(f"Latence maximale : {max(latences):.2f} ms")


if __name__ == "__main__":
    main()
