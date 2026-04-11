import random
from statistics import mean

import calcul
import intro
import loop


# Liczy kwadrat odleglosci pojedynczego rekordu od centroidu.
def point_distance_sq(row, centroid):
    total = 0.0
    for idx in range(len(row) - 1):
        if idx != 1:
            diff = centroid[idx] - row[idx]
            total += diff * diff
    return total


# Sumuje kwadraty odleglosci wszystkich rekordow w jednym klastrze.
def cluster_wcss(cluster, centroid):
    return sum(point_distance_sq(row, centroid) for row in cluster)


# Tworzy podstawowe statystyki opisowe dla jednego klastra.
def cluster_summary(cluster):
    years = [row[2] + 1910 for row in cluster]
    occurrences = [row[4] / 0.02 for row in cluster]
    female = sum(1 for row in cluster if row[1] == 50)
    male = sum(1 for row in cluster if row[1] == 100)
    states = sorted({row[0] for row in cluster})
    return {
        "size": len(cluster),
        "avg_year": round(mean(years), 1),
        "avg_occurrences": round(mean(occurrences), 1),
        "female_pct": round(female * 100 / len(cluster), 1),
        "male_pct": round(male * 100 / len(cluster), 1),
        "state_min": states[0],
        "state_max": states[-1],
    }


# Uruchamia k-means dla jednego k i zwraca statystyki oraz WCSS.
def run_for_k(k, seed=42):
    random.seed(seed)
    calcul.liczbaKlastrów = k
    loop.liczbaPowtórzeń = 6
    clusters = loop.main(print_details=False)
    non_empty = [cluster for cluster in clusters if cluster]
    summaries = [cluster_summary(cluster) for cluster in non_empty]
    summaries.sort(key=lambda item: item["size"], reverse=True)
    wcss = round(
        sum(cluster_wcss(cluster, calcul.Centroidy[idx]) for idx, cluster in enumerate(clusters) if cluster),
        2,
    )
    return {
        "k": k,
        "all_clusters": len(clusters),
        "non_empty_clusters": len(non_empty),
        "summaries": summaries,
        "wcss": wcss,
    }


# Zamienia wynik analizy na czytelny blok tekstu.
def format_result(result):
    lines = [
        f"k = {result['k']}",
        f"niepuste klastry: {result['non_empty_clusters']} / {result['all_clusters']}",
        f"wcss = {result['wcss']}",
    ]
    for idx, summary in enumerate(result["summaries"][:5], start=1):
        lines.append(
            "  klaster {idx}: size={size}, avg_year={avg_year}, avg_occ={avg_occurrences}, "
            "female={female_pct}%, male={male_pct}%".format(idx=idx, **summary)
        )
    return "\n".join(lines)


# Generuje raport tekstowy dla wybranych wartosci k.
def main():
    header = [
        "Analiza zbioru TopBabyNamesbyState dla cwiczen 3/4",
        "Badanie wplywu liczby klastrow na otrzymywane grupy danych.",
        "",
    ]
    results = [run_for_k(k) for k in (3, 4, 5, 8, 10,13,14,15,18)]
    content = "\n\n".join(header + [format_result(result) for result in results])
    with open("_calcul.txt", "w", encoding="utf-8") as handle:
        handle.write(content + "\n")
    with open("CWICZENIA_3_4_WYNIKI.txt", "w", encoding="utf-8") as handle:
        handle.write(content + "\n")
    print(content)


if __name__ == "__main__":
    main()
