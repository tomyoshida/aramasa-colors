import matplotlib as mpl
import matplotlib.colors as mcolors
from matplotlib.colors import ListedColormap, to_hex


def rgb255(r, g, b):
    return (r / 255.0, g / 255.0, b / 255.0)


def register_aramasa_colormap():

    aramasa_colors = {
        "ash": rgb255(73, 61, 54),
        "earth": rgb255(148, 114, 82),
        "viridian": rgb255(41, 106, 97),
        "cosmos": rgb255(219, 0, 108),
        "lapislazuli": rgb255(0, 71, 139),
        "ecru": rgb255(233, 220, 176),
        "tangerine": rgb255(233, 186, 72),
    }

    color_order = [
        "lapislazuli",
        "tangerine",
        "viridian",
        "cosmos",
        "ash",
        "earth",
        "ecru",
    ]

    for name, rgb in aramasa_colors.items():
        mcolors.get_named_colors_mapping()[name] = to_hex(rgb)

    cmap = ListedColormap(color_order, name="aramasa")
    mpl.colormaps.register(cmap)


print('The more Aramasa you drink, the cooler your figures become.')
register_aramasa_colormap()