import dash
from dash import dcc, html, Input, Output, callback_context
import dash_bootstrap_components as dbc
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
import json

# =====================================================================
# CONFIGURAÇÕES E CARGA DE DADOS
# =====================================================================

# Coordenadas centrais do Brasil para o mapa
CENTER_LAT, CENTER_LON = -14.272572694355336, -51.25567404158474

# Carregamento dos DataFrames
df_states = pd.read_csv("df_states.csv")
df_brasil = pd.read_csv("df_brasil.csv")

# Carregamento do Token e do GeoJSON
try:
    token = open(".mapbox_token").read()
    brazil_states = json.load(open("geojson/brazil_geo.json", "r"))
except FileNotFoundError as e:
    print(f"Erro: Certifique-se de que o arquivo {e.filename} existe.")
    raise e

# Dicionário para tradução de nomes no Dropdown
select_columns = {
    "casosAcumulado": "Casos Acumulados", 
    "casosNovos": "Novos Casos", 
    "obitosAcumulado": "Óbitos Totais",
    "obitosNovos": "Óbitos por dia"
}

# =====================================================================
# INICIALIZAÇÃO DO APP E GRÁFICOS INICIAIS
# =====================================================================

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.CYBORG])

# Estado inicial para o mapa (primeira data disponível)
df_states_init = df_states[df_states["data"] == df_states["data"].min()]

fig = px.choropleth_mapbox(
    df_states_init, 
    locations="estado",
    geojson=brazil_states, 
    center={"lat": CENTER_LAT, "lon": CENTER_LON},
    zoom=4, 
    color="casosNovos", 
    color_continuous_scale="Reds", 
    opacity=0.4,
    hover_data={"casosAcumulado": True, "casosNovos": True, "obitosNovos": True, "estado": True}
)

fig.update_layout(
    mapbox_accesstoken=token,
    paper_bgcolor="#242424",
    mapbox_style="carto-darkmatter",
    autosize=True,
    margin=go.layout.Margin(l=0, r=0, t=0, b=0),
    showlegend=False
)

# Gráfico de linha inicial (Exemplo: Rondônia)
df_data_init = df_states[df_states["estado"] == "RO"]
fig2 = go.Figure(layout={"template": "plotly_dark"})
fig2.add_trace(go.Scatter(x=df_data_init["data"], y=df_data_init["casosAcumulado"]))
fig2.update_layout(
    paper_bgcolor="#242424",
    plot_bgcolor="#242424",
    autosize=True,
    margin=dict(l=10, r=10, b=10, t=10),
)

# =====================================================================
# LAYOUT DO DASHBOARD
# =====================================================================

app.layout = dbc.Container(
    children=[
        dbc.Row([
            # Coluna de Controles (Esquerda)
            dbc.Col([
                html.Div([
                    # Logotipo removido - Título Ajustado
                    html.H5("Evolução COVID-19", style={"margin-top": "0px"}),
                    dbc.Button("BRASIL", color="primary", id="location-button", size="lg", className="w-100")
                ], style={"background-color": "#1E1E1E", "margin": "-25px", "padding": "25px"}),

                html.P("Informe a data desejada:", style={"margin-top": "40px"}),
                
                # Seletor de Data
                html.Div(className="div-for-dropdown", children=[
                    dcc.DatePickerSingle(
                        id="date-picker",
                        min_date_allowed=df_states["data"].min(),
                        max_date_allowed=df_states["data"].max(),
                        initial_visible_month=df_states["data"].min(),
                        date=df_states["data"].max(),
                        display_format="MMMM D, YYYY",
                        style={"border": "0px solid black", "width": "100%"}
                    )
                ]),

                # Cartões de Indicadores
                dbc.Row([
                    dbc.Col([
                        dbc.Card([
                            dbc.CardBody([
                                html.Span("Recuperados", className="card-text"),
                                html.H3(id="casos-recuperados-text", style={"color": "#adfc92"}),
                                html.Span("Em acompanhamento", className="card-text"),
                                html.H5(id="em-acompanhamento-text"),
                            ])
                        ], color="light", outline=True, style={"margin-top": "10px", "box-shadow": "0 4px 20px 0 rgba(0,0,0,0.2)"})
                    ], md=4),
                    
                    dbc.Col([
                        dbc.Card([
                            dbc.CardBody([
                                html.Span("Confirmados", className="card-text"),
                                html.H3(id="casos-confirmados-text", style={"color": "#389fd6"}),
                                html.Span("Novos na data", className="card-text"),
                                html.H5(id="novos-casos-text"),
                            ])
                        ], color="light", outline=True, style={"margin-top": "10px", "box-shadow": "0 4px 20px 0 rgba(0,0,0,0.2)"})
                    ], md=4),

                    dbc.Col([
                        dbc.Card([
                            dbc.CardBody([
                                html.Span("Óbitos Totais", className="card-text"),
                                html.H3(id="obitos-text", style={"color": "#DF2935"}),
                                html.Span("Óbitos na data", className="card-text"),
                                html.H5(id="obitos-na-data-text"),
                            ])
                        ], color="light", outline=True, style={"margin-top": "10px", "box-shadow": "0 4px 20px 0 rgba(0,0,0,0.2)"})
                    ], md=4),
                ]),

                # Seletor de Tipo de Gráfico e o Gráfico de Evolução
                html.Div([
                    html.P("Selecione o tipo de dado:", style={"margin-top": "25px"}),
                    dcc.Dropdown(
                        id="location-dropdown",
                        options=[{"label": v, "value": k} for k, v in select_columns.items()],
                        value="casosNovos",
                        style={"margin-top": "10px", "color": "#000"}
                    ),
                    dcc.Graph(id="line-graph", figure=fig2, style={"background-color": "#242424"})
                ])
            ], md=5, style={"padding": "25px", "background-color": "#242424"}), 

            # Coluna do Mapa (Direita)
            dbc.Col([
                dcc.Loading(
                    id="loading-1",
                    type="default",
                    children=[dcc.Graph(id="choropleth-map", figure=fig, style={'height': '100vh'})]
                )
            ], md=7)
        ])
    ], fluid=True
)

# =====================================================================
# CALLBACKS (INTERATIVIDADE)
# =====================================================================

@app.callback(
    [
        Output("casos-recuperados-text", "children"),
        Output("em-acompanhamento-text", "children"),
        Output("casos-confirmados-text", "children"),
        Output("novos-casos-text", "children"),
        Output("obitos-text", "children"),
        Output("obitos-na-data-text", "children"),
    ], 
    [Input("date-picker", "date"), Input("location-button", "children")]
)
def display_status(date, location):
    if location == "BRASIL":
        df_data_on_date = df_brasil[df_brasil["data"] == date]
    else:
        df_data_on_date = df_states[(df_states["estado"] == location) & (df_states["data"] == date)]

    def format_val(val):
        if pd.isna(val) or val == 0: return "-"
        return f'{int(val):,}'.replace(",", ".")

    if df_data_on_date.empty:
        return "-", "-", "-", "-", "-", "-"

    return (
        format_val(df_data_on_date["Recuperadosnovos"].values[0]),
        format_val(df_data_on_date["emAcompanhamentoNovos"].values[0]),
        format_val(df_data_on_date["casosAcumulado"].values[0]),
        format_val(df_data_on_date["casosNovos"].values[0]),
        format_val(df_data_on_date["obitosAcumulado"].values[0]),
        format_val(df_data_on_date["obitosNovos"].values[0]),
    )

@app.callback(
    Output("line-graph", "figure"),
    [Input("location-dropdown", "value"), Input("location-button", "children")]
)
def plot_line_graph(plot_type, location):
    if location == "BRASIL":
        df_data_on_location = df_brasil.copy()
    else:
        df_data_on_location = df_states[(df_states["estado"] == location)]
    
    fig2 = go.Figure(layout={"template": "plotly_dark"})
    
    if plot_type in ["casosNovos", "obitosNovos"]:
        fig2.add_trace(go.Bar(x=df_data_on_location["data"], y=df_data_on_location[plot_type]))
    else:
        fig2.add_trace(go.Scatter(x=df_data_on_location["data"], y=df_data_on_location[plot_type]))
    
    fig2.update_layout(
        paper_bgcolor="#242424", plot_bgcolor="#242424", autosize=True,
        margin=dict(l=10, r=10, b=10, t=10)
    )
    return fig2

@app.callback(
    Output("choropleth-map", "figure"), 
    [Input("date-picker", "date")]
)
def update_map(date):
    df_data_on_states = df_states[df_states["data"] == date]
    fig = px.choropleth_mapbox(
        df_data_on_states, locations="estado", geojson=brazil_states, 
        center={"lat": CENTER_LAT, "lon": CENTER_LON}, zoom=4, 
        color="casosAcumulado", color_continuous_scale="Reds", opacity=0.55,
        hover_data={"casosAcumulado": True, "casosNovos": True, "obitosNovos": True, "estado": False}
    )
    fig.update_layout(
        paper_bgcolor="#242424", mapbox_style="carto-darkmatter", autosize=True,
        margin=go.layout.Margin(l=0, r=0, t=0, b=0), showlegend=False,
        mapbox_accesstoken=token
    )
    return fig

@app.callback(
    Output("location-button", "children"),
    [Input("choropleth-map", "clickData"), Input("location-button", "n_clicks")]
)
def update_location(click_data, n_clicks):
    changed_id = [p['prop_id'] for p in dash.callback_context.triggered][0]
    if click_data is not None and "choropleth-map" in changed_id:
        state = click_data["points"][0]["location"]
        return f"{state}"
    return "BRASIL"

# =====================================================================
# EXECUÇÃO DO SERVIDOR
# =====================================================================
if __name__ == "__main__":
    app.run(debug=False, port=8051)