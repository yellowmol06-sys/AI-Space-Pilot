import matplotlib.pyplot as plt
import matplotlib.patches as patches


def add_furniture(ax, zone, x, y, w, h):

    zone = zone.lower()

    if "спаль" in zone:
        # Кровать
        bed = patches.Rectangle(
            (x + w * 0.2, y + h * 0.25),
            w * 0.6,
            h * 0.3,
            edgecolor="black",
            facecolor="lightgray"
        )
        ax.add_patch(bed)

        ax.text(
            x + w / 2,
            y + h * 0.4,
            "Кровать",
            ha="center",
            va="center",
            fontsize=8
        )

    elif "гост" in zone:
        # Диван
        sofa = patches.Rectangle(
            (x + w * 0.15, y + h * 0.35),
            w * 0.65,
            h * 0.2,
            edgecolor="black",
            facecolor="lightgray"
        )
        ax.add_patch(sofa)

        # Стол
        table = patches.Rectangle(
            (x + w * 0.3, y + h * 0.15),
            w * 0.35,
            h * 0.1,
            edgecolor="black",
            facecolor="white"
        )
        ax.add_patch(table)

        ax.text(
            x + w / 2,
            y + h * 0.45,
            "Диван",
            ha="center",
            va="center",
            fontsize=8
        )

    elif "кух" in zone:
        # Кухонный гарнитур
        kitchen = patches.Rectangle(
            (x + w * 0.1, y + h * 0.65),
            w * 0.8,
            h * 0.15,
            edgecolor="black",
            facecolor="lightgray"
        )
        ax.add_patch(kitchen)

        # Стол
        table = patches.Rectangle(
            (x + w * 0.25, y + h * 0.25),
            w * 0.5,
            h * 0.18,
            edgecolor="black",
            facecolor="white"
        )
        ax.add_patch(table)

        ax.text(
            x + w / 2,
            y + h * 0.72,
            "Кухня",
            ha="center",
            va="center",
            fontsize=8
        )

    elif "сануз" in zone or "ванн" in zone:
        # Ванна
        bath = patches.Rectangle(
            (x + w * 0.15, y + h * 0.55),
            w * 0.7,
            h * 0.25,
            edgecolor="black",
            facecolor="lightgray"
        )
        ax.add_patch(bath)

        # Унитаз
        toilet = patches.Ellipse(
            (x + w * 0.5, y + h * 0.3),
            w * 0.25,
            h * 0.18,
            edgecolor="black",
            facecolor="white"
        )
        ax.add_patch(toilet)


def create_floor_plan(length, width, zones, windows, doors):

    fig, ax = plt.subplots(figsize=(11, 8))

    if not zones:
        zones = ["Гостиная"]

    count = len(zones)
    zone_width = length / count

    # Функциональные зоны
    for i, zone in enumerate(zones):

        x = i * zone_width

        room = patches.Rectangle(
            (x, 0),
            zone_width,
            width,
            linewidth=2,
            edgecolor="black",
            facecolor="white"
        )

        ax.add_patch(room)

        ax.text(
            x + zone_width / 2,
            width - 0.5,
            zone,
            ha="center",
            va="center",
            fontsize=11,
            fontweight="bold"
        )

        add_furniture(
            ax,
            zone,
            x,
            0,
            zone_width,
            width
        )

    # Внешние стены
    outer = patches.Rectangle(
        (0, 0),
        length,
        width,
        linewidth=4,
        edgecolor="black",
        facecolor="none"
    )

    ax.add_patch(outer)

    # ОКНА
    window_count = max(0, int(windows))

    for i in range(window_count):

        x = (i + 1) * length / (window_count + 1)

        ax.plot(
            [x - 0.4, x + 0.4],
            [width, width],
            color="blue",
            linewidth=7,
            solid_capstyle="butt"
        )

        ax.text(
            x,
            width + 0.15,
            "Окно",
            ha="center",
            fontsize=8
        )

    # ДВЕРИ
    door_count = max(0, int(doors))

    for i in range(door_count):

        x = (i + 1) * length / (door_count + 1)

        ax.plot(
            [x - 0.45, x + 0.45],
            [0, 0],
            color="white",
            linewidth=8
        )

        ax.plot(
            [x - 0.45, x],
            [0, 0.45],
            linestyle="--",
            color="black",
            linewidth=1
        )

        ax.text(
            x,
            -0.35,
            "Дверь",
            ha="center",
            fontsize=8
        )

    # Размеры
    ax.text(
        length / 2,
        -0.6,
        f"Длина: {length} м",
        ha="center",
        fontsize=10
    )

    ax.text(
        -0.45,
        width / 2,
        f"Ширина: {width} м",
        rotation=90,
        va="center",
        fontsize=10
    )

    ax.set_title(
        "AI Space Pilot — концептуальная 2D-планировка",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlim(-0.8, length + 0.5)
    ax.set_ylim(-0.9, width + 0.6)

    ax.set_aspect("equal")

    ax.set_xlabel("Размер по горизонтали, м")
    ax.set_ylabel("Размер по вертикали, м")

    ax.grid(
        True,
        linestyle=":",
        alpha=0.25
    )

    plt.tight_layout()

    return fig