import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist
from scipy.cluster.hierarchy import linkage, optimal_leaf_ordering
import plotly.figure_factory as ff

file_path   = r"C:\Users\PC\Downloads\student_dropout_behavior_dataset.csv"
output_html = r"C:\Users\PC\Apps\Data_visualization\dendrogram_variables.html"

df = pd.read_csv(file_path)
num = df.select_dtypes(include='number').copy()

for col in ['student_id', 'id', 'ID']:
    if col in num.columns:
        num.drop(columns=col, inplace=True)

RENAME_MAP = {
    'quiz1_marks': 'Q1',
    'quiz2_marks': 'Q2',
    'quiz3_marks': 'Q3',
    'midterm_marks': 'Mid',
    'final_marks': 'Final',
    'previous_gpa': 'PrevGPA',
    'lectures_attended': 'Lectures',
    'labs_attended': 'Labs',
    'age': 'Age'
}
num.rename(columns={k: v for k, v in RENAME_MAP.items() if k in num.columns}, inplace=True)

num.replace([np.inf, -np.inf], np.nan, inplace=True)

nan_ratio = num.isna().mean()
drop_nan_cols = nan_ratio[nan_ratio > 0.40].index.tolist()
if drop_nan_cols:
    print("Eliminadas por exceso de NaN:", drop_nan_cols)
    num.drop(columns=drop_nan_cols, inplace=True)

num = num.apply(lambda s: s.fillna(s.median()))

const_cols = [c for c in num.columns if num[c].nunique(dropna=True) <= 1]
if const_cols:
    print("Eliminadas por varianza cero:", const_cols)
    num.drop(columns=const_cols, inplace=True)

num = (num - num.mean()) / num.std(ddof=0)

X = num.T  
print(f"Agrupando {X.shape[0]} variables...")

D = pdist(X, metric='euclidean')
Z = linkage(D, method='ward')
Z = optimal_leaf_ordering(Z, D)

color_threshold = 0.7 * Z[:, 2].max()

fig = ff.create_dendrogram(
    X,
    orientation='left',
    labels=X.index.tolist(),
    linkagefun=lambda _: Z,
    color_threshold=color_threshold
)

AESTHETIC_COLORS = [
    '#E6194B', '#3CB44B', '#FFE119', '#4363D8', '#F58231', '#911EB4',
    '#42D4F4', '#F032E6', '#BFEF45', '#FABED4', '#469990', '#DCBEFF',
    '#9A6324', '#FFFAC8', '#800000', '#AAFFC3', '#808000', '#FFD8B1',
    '#000075', '#808080'
]

for i, trace in enumerate(fig.data):
    color_index = i % len(AESTHETIC_COLORS)
    trace.update(
        line=dict(color=AESTHETIC_COLORS[color_index], width=2.5),
        hoverinfo='x', 
        hovertemplate='Distancia: %{x:.2f}<extra></extra>'
    )

n_vars = X.shape[0]

title_text = f"<b>Similitud entre Variables de Rendimiento y Asistencia</b><br><sup>Dendrograma de Variables (Método Ward)</sup>"

fig.update_layout(
    title=title_text,
    title_x=0.5,
    template="plotly_white",
    width=1100,
    height=max(500, 30 * n_vars),
    font=dict(
        family="Arial, sans-serif",
        size=14,
        color="#333333"
    ),
    xaxis_title="Distancia de Agrupación (Ward)",
    xaxis=dict(
        gridcolor='#F0F0F0',
        zeroline=False,
        showline=True,
        linecolor='#B0B0B0'
    ),
    yaxis=dict(
        showline=True,
        linecolor='#B0B0B0'
    ),
    margin=dict(l=170, r=40, t=90, b=40),
    hoverlabel=dict(
        bgcolor="white",
        font_size=12
    )
)

fig.show()
fig.write_html(output_html)
print(f"\nDendrograma estético guardado en: {output_html}")