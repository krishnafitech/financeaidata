"""Build the Excel workbook and the three diagrams for the recording.

  python make_recording_files.py

Writes v01_forecast_backtest.xlsx and financeaidata-v01-img1.png to img3.png.
All numbers come from v01_forecast_backtest.py, so both always agree.
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import xlsxwriter
from matplotlib.patches import FancyBboxPatch, Rectangle

import v01_forecast_backtest as lab

INK, GREY, LINE, BLUE, LIGHT, PALE, BAR = "#1f2933", "#6b7280", "#d9dee5", "#2f6fb0", "#e3edf8", "#f4f6f8", "#c9d3de"
plt.rcParams["font.family"] = ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"]

data = lab.revenue(1)
one = lab.backtest(data)
runs = {"Trend and season, 39 months": lab.many(lab.revenue).mean(),
        "Trend and season, 24 months": lab.many(lab.revenue, 24).mean(),
        "No trend, no season": lab.many(lab.flat).mean()}


# diagrams ------------------------------------------------------------------
def canvas(title, sub, note):
    fig = plt.figure(figsize=(16, 9), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1600)
    ax.set_ylim(900, 0)
    ax.axis("off")
    ax.text(80, 100, title, size=30, weight="bold", color=INK, va="center")
    ax.text(80, 152, sub, size=18, color=GREY, va="center")
    ax.text(80, 856, note, size=14, color=GREY, va="center")
    ax.text(1520, 856, "financeaidata.com", size=14, color=GREY, va="center", ha="right")
    return fig, ax


def box(ax, x, y, w, h, blue=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=8", lw=1.2,
                                fc=LIGHT if blue else PALE, ec="#b9d0ea" if blue else LINE))


def bars(ax, values, best, x, y, label, width, top, step=78, h=50):
    for i, (name, v) in enumerate(values.items()):
        yy = y + i * step
        ax.text(x, yy + h / 2, name, size=18, color=INK, va="center")
        ax.add_patch(Rectangle((x + label, yy), v / top * width, h, color=BLUE if name == best else BAR, lw=0))
        ax.text(x + label + v / top * width + 14, yy + h / 2, f"{v:.1f}%", size=19, color=INK, va="center",
                weight="bold" if name == best else "normal")


def diagrams():
    fig, ax = canvas("How I test the four forecasts", "12 synthetic revenue series, 45 months each", "Synthetic data")
    w = 1440 / 45
    for i in range(45):
        ax.add_patch(Rectangle((80 + i * w, 225), w - 2, 74, color=LIGHT if i < lab.TRAIN else BLUE, lw=0))
    ax.text(80, 330, "39 months: every method sees these", size=18, color=INK, va="center")
    ax.text(1520, 330, "6 months: kept out of sight", size=18, color=BLUE, va="center", ha="right")
    text = ["Average of the last\n12 months, held flat", "Repeat the value from\n12 months ago",
            "The same value,\nwith 5% added", "Learns the level, the\ntrend and the season"]
    for i, (m, t) in enumerate(zip(lab.METHODS, text)):
        x = 80 + i * 366
        box(ax, x, 400, 342, 180, m == "Holt-Winters")
        ax.text(x + 26, 440, m, size=19, weight="bold", color=INK, va="center")
        ax.text(x + 26, 512, t, size=17, color=GREY, va="center", linespacing=1.5)
    box(ax, 80, 625, 1440, 90)
    ax.text(106, 670, "Error = average of |forecast - actual| / actual, over 6 months and 12 series. Lower is better.",
            size=19, color=INK, va="center")
    fig.savefig("financeaidata-v01-img1.png")

    fig, ax = canvas("Error on the six unseen months", "One dataset, 12 series, 39 months of history",
                     "Synthetic data, seed 1. Average error (MAPE), lower is better.")
    v = one.mean()
    bars(ax, v, "Holt-Winters", 80, 250, 330, 900, v.max(), step=118, h=70)
    fig.savefig("financeaidata-v01-img2.png")

    fig, ax = canvas("The winner depends on the data", "Average error over 20 datasets of each kind",
                     "Synthetic data. Average error (MAPE), lower is better.")
    for x, head, key, best in ((80, "Growth and a yearly season", "Trend and season, 39 months", "Holt-Winters"),
                               (830, "No trend, no season", "No trend, no season", "12-month average")):
        ax.text(x, 235, head, size=21, weight="bold", color=INK, va="center")
        bars(ax, runs[key], best, x, 280, 275, 310, 10.5)
    box(ax, 80, 640, 1440, 90, True)
    ax.text(106, 685, "First ask if the account has a pattern. Then pick the method.", size=20, color=INK, va="center")
    fig.savefig("financeaidata-v01-img3.png")


# workbook ----------------------------------------------------------------------
def workbook():
    wb = xlsxwriter.Workbook("v01_forecast_backtest.xlsx")

    def fmt(**k):
        return wb.add_format({"font_name": "Arial", "font_size": 12, "font_color": INK, **k})

    head = fmt(bold=True, bg_color=LIGHT, bottom=1, bottom_color="#b9d0ea", text_wrap=True, valign="top")
    num, text, test = fmt(num_format="0.0"), fmt(), fmt(num_format="0.0", bg_color=LIGHT)
    pct, total = fmt(num_format="0.0%"), fmt(num_format="0.0%", bold=True, bg_color=LIGHT)
    title, sub = fmt(font_size=16, bold=True), fmt(font_size=11, font_color=GREY)

    def sheet(name, t, s):
        ws = wb.add_worksheet(name)
        ws.hide_gridlines(2)
        ws.set_landscape()
        ws.fit_to_pages(1, 1)
        ws.set_default_row(19)
        ws.write(0, 0, t, title)
        ws.write(1, 0, s, sub)
        return ws

    ws = sheet("Data", "Monthly revenue, 12 synthetic series",
               "45 months. The shaded rows are the last 6 months, kept out of sight for the test.")
    for j, c in enumerate(["Month", *data]):
        ws.write(3, j, c, head)
    for i, (month, row) in enumerate(data.iterrows()):
        shade = i >= lab.TRAIN
        ws.write(4 + i, 0, str(month), test if shade else text)
        for j, v in enumerate(row):
            ws.write_number(4 + i, j + 1, round(v, 2), test if shade else num)
    ws.set_column(0, 0, 12)
    ws.set_column(1, 12, 14)
    ws.set_row(3, 36)
    ws.freeze_panes(4, 1)

    name = "Subscription North"
    y = data[name].to_numpy()
    f = lab.forecasts(y[:lab.TRAIN])
    ws = sheet("One series", f"One series by formula: {name}",
               "The three baselines are Excel formulas on the Data sheet. Holt-Winters comes from the Python file.")
    for j, c in enumerate(["Month", "Actual", *lab.METHODS]):
        ws.write(3, j, c, head)
    for k in range(6):
        r, src = 4 + k, 5 + lab.TRAIN + k
        ws.write(r, 0, str(data.index[lab.TRAIN + k]), text)
        ws.write_formula(r, 1, f"=Data!B{src}", num, y[lab.TRAIN + k])
        ws.write_formula(r, 2, "=AVERAGE(Data!B$32:B$43)", num, f["12-month average"][k])
        ws.write_formula(r, 3, f"=Data!B{src - 12}", num, f["Same month last year"][k])
        ws.write_formula(r, 4, f"=D{r + 1}*1.05", num, f["Last year + 5%"][k])
        ws.write_number(r, 5, round(float(f["Holt-Winters"][k]), 2), num)
    ws.write(10, 0, "Error (MAPE)", head)
    ws.write(10, 1, "", head)
    for j, m in enumerate(lab.METHODS):
        c = "CDEF"[j]
        ws.write_formula(10, 2 + j, f"=SUMPRODUCT(ABS({c}5:{c}10-$B5:$B10)/$B5:$B10)/6", total,
                         one.loc[name, m] / 100)
    ws.set_column(0, 5, 19)
    ws.set_row(3, 36)

    ws = sheet("Results", "Error by series (MAPE)",
               "Seed 1. Average of |forecast - actual| / actual on the 6 unseen months. Lower is better.")
    for j, c in enumerate(["Series", *lab.METHODS]):
        ws.write(3, j, c, head)
        ws.write(19, j, "Average over 20 datasets" if j == 0 else c, head)
    for i, (s, row) in enumerate(one.iterrows()):
        ws.write(4 + i, 0, s, text)
        for j, v in enumerate(row):
            ws.write_number(4 + i, j + 1, v / 100, pct)
    ws.write(16, 0, "Average", head)
    for j, m in enumerate(lab.METHODS):
        c = "BCDE"[j]
        ws.write_formula(16, j + 1, f"=AVERAGE({c}5:{c}16)", total, one[m].mean() / 100)
    for i, (n, row) in enumerate(runs.items()):
        ws.write(20 + i, 0, n, text)
        for j, v in enumerate(row):
            ws.write_number(20 + i, j + 1, v / 100, pct)
    ws.set_column(0, 0, 32)
    ws.set_column(1, 4, 19)
    ws.set_row(3, 36)
    ws.set_row(19, 36)

    ws = sheet("Chart", "Charts", "Left: the 6 unseen months of one series. Right: average error by method, seed 1.")
    line = wb.add_chart({"type": "line"})
    for j, (color, width) in enumerate([(INK, 2.75), ("#b4bec9", 1.75), ("#8fa1b3", 1.75), ("#9dbfe0", 1.75),
                                        (BLUE, 2.75)]):
        line.add_series({"name": ["One series", 3, 1 + j], "categories": ["One series", 4, 0, 9, 0],
                         "values": ["One series", 4, 1 + j, 9, 1 + j], "line": {"color": color, "width": width}})
    font = {"size": 13, "bold": False, "color": INK}
    line.set_title({"name": f"{name}: actual against four forecasts", "name_font": font})
    line.set_y_axis({"min": 130, "num_format": "0", "major_gridlines": {"visible": True, "line": {"color": LINE}}})
    line.set_legend({"position": "bottom"})
    line.set_size({"width": 760, "height": 470})
    ws.insert_chart("A4", line)
    bar = wb.add_chart({"type": "bar"})
    bar.add_series({"categories": ["Results", 3, 1, 3, 4], "values": ["Results", 16, 1, 16, 4], "gap": 60,
                    "points": [{"fill": {"color": BAR}}] * 3 + [{"fill": {"color": BLUE}}],
                    "data_labels": {"value": True, "num_format": "0.0%"}})
    bar.set_title({"name": "Average error, 12 series", "name_font": font})
    bar.set_legend({"none": True})
    bar.set_y_axis({"reverse": True})
    bar.set_x_axis({"visible": False, "major_gridlines": {"visible": False}})
    bar.set_size({"width": 620, "height": 470})
    ws.insert_chart("M4", bar)

    ws = sheet("Diagram", "How the test works", "Top: the test. Bottom: the result to end on.")
    for cell, n in (("A4", 1), ("A31", 3)):
        ws.insert_image(cell, f"financeaidata-v01-img{n}.png", {"x_scale": 0.55, "y_scale": 0.55})
    wb.close()


if __name__ == "__main__":
    diagrams()
    workbook()
    print("Wrote v01_forecast_backtest.xlsx and 3 diagrams")
