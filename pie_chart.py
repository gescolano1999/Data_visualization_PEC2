import plotly.express as px
import pandas as pd

brands = [
    'Samsung','Huawei','Apple','Xiaomi','OPPO',
    'LG','Lenovo','ZTE','vivo','Sony',
    'RIM','HTC','Nokia','Transsion','Others'
]
shares = [
    19.0, 0.0, 18.20, 13.50, 0.0,
    0.0, 0.0, 8.90, 0.0, 0.0,
    0.0, 0.0, 0.0, 9.0, 31.40
]

df = pd.DataFrame({'Brand': brands, 'Share': shares})

df = df[df['Share'] > 0]

df = df.sort_values(by='Share', ascending=False).reset_index(drop=True)

fig = px.pie(
    df,
    names='Brand',
    values='Share',
    title='Cuota de Mercado de Smartphones por Marca (Q3 2025)',
    color_discrete_sequence=px.colors.qualitative.Pastel1,
    hole=0.4
)

fig.update_traces(
    sort=False,
    direction='clockwise', 
    rotation=0,
    textposition='outside',
    textinfo='percent+label',
    marker=dict(line=dict(color='#FFFFFF', width=2)),
    hovertemplate="<b>%{label}</b><br>Cuota: %{value}%<extra></extra>"
)

fig.update_layout(
    title_x=0.5,
    showlegend=False,
    font=dict(size=16, family="Arial, sans-serif"),
    height=600,
    hoverlabel=dict(
        bgcolor="white",
        font_size=14,
        font_family="Arial"
    )
)

fig.show()

output_path = r"C:\Users\PC\Apps\Data_visualization\pie_smartphones.html"
fig.write_html(output_path)