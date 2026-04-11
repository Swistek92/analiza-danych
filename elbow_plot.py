from analyze_kmeans import run_for_k


# Rysuje prosty wykres lokciowy w formacie SVG na podstawie punktow k-WCSS.
def generate_svg(points, output_path):
    width = 900
    height = 520
    margin_left = 90
    margin_right = 40
    margin_top = 40
    margin_bottom = 80
    plot_width = width - margin_left - margin_right
    plot_height = height - margin_top - margin_bottom

    ks = [k for k, _ in points]
    values = [value for _, value in points]
    min_k = min(ks)
    max_k = max(ks)
    min_value = min(values)
    max_value = max(values)
    value_span = max(max_value - min_value, 1.0)
    k_span = max(max_k - min_k, 1)

    def x_pos(k):
        return margin_left + ((k - min_k) / k_span) * plot_width

    def y_pos(value):
        scaled = (value - min_value) / value_span
        return margin_top + plot_height - scaled * plot_height

    polyline_points = " ".join(f"{x_pos(k):.1f},{y_pos(value):.1f}" for k, value in points)
    y_ticks = 5
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{width / 2:.1f}" y="24" text-anchor="middle" font-size="22" font-family="Arial">Wykres lokciowy (WCSS)</text>',
        f'<line x1="{margin_left}" y1="{height - margin_bottom}" x2="{width - margin_right}" y2="{height - margin_bottom}" stroke="black" stroke-width="2"/>',
        f'<line x1="{margin_left}" y1="{margin_top}" x2="{margin_left}" y2="{height - margin_bottom}" stroke="black" stroke-width="2"/>',
    ]

    for tick in range(y_ticks + 1):
        value = min_value + (value_span * tick / y_ticks)
        y = y_pos(value)
        svg.append(
            f'<line x1="{margin_left}" y1="{y:.1f}" x2="{width - margin_right}" y2="{y:.1f}" stroke="#dddddd" stroke-width="1"/>'
        )
        svg.append(
            f'<text x="{margin_left - 10}" y="{y + 5:.1f}" text-anchor="end" font-size="12" font-family="Arial">{value:.0f}</text>'
        )

    for k in ks:
        x = x_pos(k)
        svg.append(
            f'<line x1="{x:.1f}" y1="{margin_top}" x2="{x:.1f}" y2="{height - margin_bottom}" stroke="#eeeeee" stroke-width="1"/>'
        )
        svg.append(
            f'<text x="{x:.1f}" y="{height - margin_bottom + 24}" text-anchor="middle" font-size="12" font-family="Arial">{k}</text>'
        )

    svg.append(f'<polyline fill="none" stroke="#0b6efd" stroke-width="3" points="{polyline_points}"/>')

    for k, value in points:
        x = x_pos(k)
        y = y_pos(value)
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#dc3545"/>')
        svg.append(
            f'<text x="{x:.1f}" y="{y - 10:.1f}" text-anchor="middle" font-size="11" font-family="Arial">{value:.0f}</text>'
        )

    svg.append(
        f'<text x="{width / 2:.1f}" y="{height - 24}" text-anchor="middle" font-size="16" font-family="Arial">Liczba klastrow k</text>'
    )
    svg.append(
        f'<text x="22" y="{height / 2:.1f}" transform="rotate(-90 22 {height / 2:.1f})" text-anchor="middle" font-size="16" font-family="Arial">WCSS</text>'
    )
    svg.append("</svg>")

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(svg) + "\n")


# Liczy WCSS dla kolejnych k i zapisuje dane oraz wykres lokciowy.
def main():
    points = []
    lines = ["k,wcss"]
    for k in range(2, 31):
        result = run_for_k(k)
        points.append((k, result["wcss"]))
        lines.append(f"{k},{result['wcss']}")

    with open("ELBOW_DATA.csv", "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")

    generate_svg(points, "ELBOW_PLOT4.svg")

    print("Wygenerowano:")
    print("ELBOW_DATA.csv")
    print("ELBOW_PLOT.svg")
    print("")
    for k, value in points:
        print(f"k={k}: WCSS={value}")


if __name__ == "__main__":
    main()
