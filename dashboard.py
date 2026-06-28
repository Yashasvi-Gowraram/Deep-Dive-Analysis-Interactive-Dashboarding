import pandas as pd
import plotly.express as px
import dash
from dash import dcc, html, Input, Output

df = pd.read_excel("employee_dataset.xlsx")

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Employee Analytics Dashboard", style={"textAlign": "center"}),

    html.Div([
        html.Label("Filter by Department:"),
        dcc.Dropdown(
            id="dept-filter",
            options=[{"label": d, "value": d} for d in df["Department"].unique()],
            multi=True,
            placeholder="All Departments"
        )
    ], style={"width": "50%", "margin": "auto"}),

    html.Div([
        dcc.Graph(id="salary-chart"),
        dcc.Graph(id="perf-chart"),
        dcc.Graph(id="exp-chart"),
    ])
])

@app.callback(
    [Output("salary-chart", "figure"),
     Output("perf-chart", "figure"),
     Output("exp-chart", "figure")],
    Input("dept-filter", "value")
)
def update_charts(selected_depts):
    filtered = df if not selected_depts else df[df["Department"].isin(selected_depts)]

    fig1 = px.bar(filtered.groupby("Department")["Annual Salary (INR)"].mean().reset_index(),
                  x="Department", y="Annual Salary (INR)", title="Avg Salary by Department")

    fig2 = px.scatter(filtered, x="Experience (Years)", y="Performance Rating",
                      color="Department", title="Performance vs Experience")

    fig3 = px.histogram(filtered, x="Performance Rating", nbins=10,
                        title="Performance Rating Distribution")

    return fig1, fig2, fig3

if __name__ == "__main__":
    app.run(debug=True)