import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_TICK_LABEL_POSITION

df = pd.read_csv("data/superstore_clean.csv", parse_dates=["order_date"])
NAVY = RGBColor(0x1F, 0x4E, 0x79)

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)

def slide(title):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bar = s.shapes.add_shape(1, 0, 0, prs.slide_width, Inches(1.1))
    bar.fill.solid(); bar.fill.fore_color.rgb = NAVY; bar.line.fill.background()
    bar.text_frame.text = title
    bar.text_frame.paragraphs[0].font.size = Pt(28)
    return s

def text(s, lines, x, y, w, size=18):
    tf = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(2)).text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line; p.font.size = Pt(size); p.space_after = Pt(12)

def chart(s, data, name, kind=XL_CHART_TYPE.COLUMN_CLUSTERED, x=0.5, w=8.3):
    cd = CategoryChartData()
    cd.categories = [str(i) for i in data.index]
    cd.add_series(name, [round(v) for v in data.values])
    c = s.shapes.add_chart(kind, Inches(x), Inches(1.4), Inches(w), Inches(5.6), cd).chart
    c.has_legend = False
    c.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
    c.has_title = True; c.chart_title.text_frame.text = name
    c.font.size = Pt(12)
    ser = c.plots[0].series[0]
    if kind == XL_CHART_TYPE.LINE:
        ser.format.line.color.rgb = NAVY; ser.smooth = False
    else:
        ser.format.fill.solid(); ser.format.fill.fore_color.rgb = NAVY
        ser.invert_if_negative = False

s = slide("Superstore Sales Dashboard - Summary")
text(s, ["Data: Sample Superstore, 9,994 order lines, 2019 to 2022",
         "Goal: track sales, profit and growth, and see where money is lost"], 1, 2.5, 11, 24)

s = slide("Key numbers (2019 - 2022)")
text(s, ["Total sales: $2,297,201", "Total profit: $286,397", "Profit margin: 12.5%",
         "Orders: 5,009", "Sales growth 2022 vs 2021: 20.4%"], 1, 1.8, 11, 28)

s = slide("Sales trend by month")
m = df.groupby(df.order_date.dt.strftime("%Y-%m")).sales.sum()
chart(s, m, "Monthly sales ($)", XL_CHART_TYPE.LINE)
text(s, ["Sales dipped slightly in 2020, then grew in 2021 and 2022.",
         "September, November and December are the strongest months."], 9.1, 2, 3.8)

s = slide("Regions")
chart(s, df.groupby("region").profit.sum().sort_values(ascending=False), "Profit by region ($)")
text(s, ["West earns the most profit ($108k).",
         "Central has more sales than South but less profit (7.9% margin)."], 9.1, 2, 3.8)

s = slide("Products")
chart(s, df.groupby("subcategory").profit.sum().sort_values(ascending=False), "Profit by sub-category ($)")
text(s, ["Copiers, Phones and Accessories earn the most.",
         "Tables lose about $17.7k and Bookcases about $3.5k.",
         "Furniture margin is only 2.5%."], 9.1, 2, 3.8)

s = slide("Effect of discount")
d = pd.cut(df.discount, [-1, 0, 0.2, 1], labels=["No discount", "Up to 20%", "Above 20%"])
chart(s, df.groupby(d, observed=True).profit.sum(), "Profit by discount level ($)")
text(s, ["Order lines with more than 20% discount lost about $135k in total.",
         "This is a pattern in the data, not proof that discount is the only reason."], 9.1, 2, 3.8)

s = slide("Dashboard view (web version)")
s.shapes.add_picture("screenshots/overview.png", Inches(2.7), Inches(1.25), height=Inches(6.1))

s = slide("Recommendations")
text(s, ["1. Review discounts above 20% and ask for approval before giving them.",
         "2. Check pricing and costs of Tables and Bookcases.",
         "3. Look into why the Central region has a low margin.",
         "4. Plan stock and staff early for September to December.",
         "5. Keep pushing Technology, especially Copiers and Phones."], 1, 1.8, 11.3, 24)

prs.save("Sales_Dashboard_Summary.pptx")
print("saved")
