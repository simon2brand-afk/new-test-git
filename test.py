import dash
from dash import html, dcc, Input, Output
import plotly.express as px
import pandas as pd

# נתוני דוגמה
df = px.data.iris()

# יצירת אפליקציית Dash
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("דשבורד אינטראקטיבי לדוגמה"),
    html.Label("בחר משתנה X:"),
    dcc.Dropdown(
        id='x_axis',
        options=[{'label': col, 'value': col} for col in ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']],
        value='sepal_length'
    ),
    html.Label("בחר משתנה Y:"),
    dcc.Dropdown(
        id='y_axis',
        options=[{'label': col, 'value': col} for col in ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']],
        value='sepal_width'
    ),
    dcc.Graph(id='scatter_plot')
])

@app.callback(
    Output('scatter_plot', 'figure'),
    Input('x_axis', 'value'),
    Input('y_axis', 'value')
)
def update_graph(x_col, y_col):
    fig = px.scatter(
        df, x=x_col, y=y_col, color='species',
        title=f"גרף פיזור של {x_col} מול {y_col}"
    )
    return fig

if __name__ == '__main__':
    app.run_server(debug=True)