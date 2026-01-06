import dash
from dash import html, dcc, Input, Output
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def init_dash2(app):
    """
    Initialisation du Dashboard Énergie Solaire
    Analyse complète de la production d'énergie solaire avec KPIs et visualisations
    """
    
    # Chargement et préparation des données
    df = pd.read_csv("data/salar_data.csv", sep=";")
    
    # Conversion correcte des dates (format: DD/MM/YYYY HH:MM)
    df["DateTime"] = pd.to_datetime(df["DateTime"], format="%d/%m/%Y %H:%M")
    
    # Création de l'application Dash
    dash_app = dash.Dash(
        __name__,
        server=app,
        url_base_pathname="/dash2/",
        suppress_callback_exceptions=True
    )

    # Calcul des KPIs principaux
    total_dc_power = df["DC_Power"].sum()
    total_ac_power = df["AC_Power"].sum()
    avg_irradiation = df["Irradiation"].mean()
    avg_temp_module = df["Module_Temperature"].mean()
    avg_temp_ambient = df["Ambient_Temperature"].mean()
    total_yield = df["Total_Yield"].max()
    efficiency = (total_ac_power / total_dc_power * 100) if total_dc_power > 0 else 0

    # Palette de couleurs solaire
    colors = {
        "background": "#f0f2f5",
        "primary": "#FDB813",  # Jaune solaire
        "secondary": "#FF6B35",  # Orange
        "success": "#32CD32",  # Vert
        "warning": "#FF4500",  # Rouge-orange
        "info": "#1E90FF",  # Bleu
        "text": "#1a1a1a",
        "light": "#FFF9E6"
    }

    # Layout du dashboard
    dash_app.layout = html.Div(
        style={"backgroundColor": colors["background"], "fontFamily": "Arial", "minHeight": "100vh"},
        children=[
            # En-tête
            html.Div([
                html.H1(
                    "☀️ Dashboard Énergie Solaire - Analyse de Production",
                    style={
                        "textAlign": "center",
                        "color": colors["primary"],
                        "padding": "30px",
                        "marginBottom": "0",
                        "fontSize": "2.5rem",
                        "fontWeight": "700",
                        "textShadow": "2px 2px 4px rgba(0,0,0,0.1)"
                    }
                ),
                html.P(
                    "Monitoring et analyse détaillée de la production d'énergie solaire",
                    style={
                        "textAlign": "center",
                        "color": colors["text"],
                        "fontSize": "1.2rem",
                        "marginTop": "0",
                        "paddingBottom": "20px"
                    }
                )
            ], style={
                "backgroundColor": "white",
                "marginBottom": "30px",
                "boxShadow": "0 4px 6px rgba(0,0,0,0.1)",
                "borderRadius": "10px"
            }),

            # Section KPIs
            html.Div([
                # DC Power
                html.Div([
                    html.Div([
                        html.I(className='fas fa-bolt', style={'fontSize': '2.5rem', 'color': colors['primary'], 'marginBottom': '10px'}),
                        html.H4("⚡ DC Power Total", style={"color": colors["text"], "marginBottom": "10px", "fontSize": "1rem"}),
                        html.H2(f"{total_dc_power:,.0f} kW", style={"color": colors["primary"], "margin": "0", "fontSize": "2rem", "fontWeight": "700"})
                    ], style={
                        "backgroundColor": "white",
                        "padding": "25px",
                        "borderRadius": "15px",
                        "boxShadow": "0 8px 16px rgba(0,0,0,0.1)",
                        "textAlign": "center",
                        "height": "100%"
                    })
                ], style={"width": "16%", "display": "inline-block", "margin": "0.5%", "verticalAlign": "top"}),

                # AC Power
                html.Div([
                    html.Div([
                        html.I(className='fas fa-plug', style={'fontSize': '2.5rem', 'color': colors['info'], 'marginBottom': '10px'}),
                        html.H4("🔌 AC Power Total", style={"color": colors["text"], "marginBottom": "10px", "fontSize": "1rem"}),
                        html.H2(f"{total_ac_power:,.0f} kW", style={"color": colors["info"], "margin": "0", "fontSize": "2rem", "fontWeight": "700"})
                    ], style={
                        "backgroundColor": "white",
                        "padding": "25px",
                        "borderRadius": "15px",
                        "boxShadow": "0 8px 16px rgba(0,0,0,0.1)",
                        "textAlign": "center",
                        "height": "100%"
                    })
                ], style={"width": "16%", "display": "inline-block", "margin": "0.5%", "verticalAlign": "top"}),

                # Irradiation
                html.Div([
                    html.Div([
                        html.I(className='fas fa-sun', style={'fontSize': '2.5rem', 'color': colors['secondary'], 'marginBottom': '10px'}),
                        html.H4("☀️ Irradiation Moy.", style={"color": colors["text"], "marginBottom": "10px", "fontSize": "1rem"}),
                        html.H2(f"{avg_irradiation:.3f}", style={"color": colors["secondary"], "margin": "0", "fontSize": "2rem", "fontWeight": "700"})
                    ], style={
                        "backgroundColor": "white",
                        "padding": "25px",
                        "borderRadius": "15px",
                        "boxShadow": "0 8px 16px rgba(0,0,0,0.1)",
                        "textAlign": "center",
                        "height": "100%"
                    })
                ], style={"width": "16%", "display": "inline-block", "margin": "0.5%", "verticalAlign": "top"}),

                # Température Module
                html.Div([
                    html.Div([
                        html.I(className='fas fa-thermometer-half', style={'fontSize': '2.5rem', 'color': colors['warning'], 'marginBottom': '10px'}),
                        html.H4("🌡️ Temp. Module", style={"color": colors["text"], "marginBottom": "10px", "fontSize": "1rem"}),
                        html.H2(f"{avg_temp_module:.1f}°C", style={"color": colors["warning"], "margin": "0", "fontSize": "2rem", "fontWeight": "700"})
                    ], style={
                        "backgroundColor": "white",
                        "padding": "25px",
                        "borderRadius": "15px",
                        "boxShadow": "0 8px 16px rgba(0,0,0,0.1)",
                        "textAlign": "center",
                        "height": "100%"
                    })
                ], style={"width": "16%", "display": "inline-block", "margin": "0.5%", "verticalAlign": "top"}),

                # Total Yield
                html.Div([
                    html.Div([
                        html.I(className='fas fa-chart-area', style={'fontSize': '2.5rem', 'color': colors['success'], 'marginBottom': '10px'}),
                        html.H4("📊 Total Yield", style={"color": colors["text"], "marginBottom": "10px", "fontSize": "1rem"}),
                        html.H2(f"{total_yield:,.0f} kWh", style={"color": colors["success"], "margin": "0", "fontSize": "1.8rem", "fontWeight": "700"})
                    ], style={
                        "backgroundColor": "white",
                        "padding": "25px",
                        "borderRadius": "15px",
                        "boxShadow": "0 8px 16px rgba(0,0,0,0.1)",
                        "textAlign": "center",
                        "height": "100%"
                    })
                ], style={"width": "16%", "display": "inline-block", "margin": "0.5%", "verticalAlign": "top"}),

                # Efficacité
                html.Div([
                    html.Div([
                        html.I(className='fas fa-percentage', style={'fontSize': '2.5rem', 'color': '#9333EA', 'marginBottom': '10px'}),
                        html.H4("⚙️ Efficacité", style={"color": colors["text"], "marginBottom": "10px", "fontSize": "1rem"}),
                        html.H2(f"{efficiency:.1f}%", style={"color": "#9333EA", "margin": "0", "fontSize": "2rem", "fontWeight": "700"})
                    ], style={
                        "backgroundColor": "white",
                        "padding": "25px",
                        "borderRadius": "15px",
                        "boxShadow": "0 8px 16px rgba(0,0,0,0.1)",
                        "textAlign": "center",
                        "height": "100%"
                    })
                ], style={"width": "16%", "display": "inline-block", "margin": "0.5%", "verticalAlign": "top"}),
            ], style={"marginBottom": "30px", "padding": "0 20px"}),

            # Section Filtres
            html.Div([
                html.H3("🔍 Filtres d'Analyse", style={"color": colors["text"], "marginBottom": "20px", "fontSize": "1.5rem"}),
                
                html.Div([
                    html.Div([
                        html.Label("Mois:", style={"fontWeight": "bold", "color": colors["text"], "marginBottom": "8px", "display": "block"}),
                        dcc.Dropdown(
                            id="month-filter",
                            options=[{"label": "Tous les mois", "value": 0}] +
                                    [{"label": f"Mois {m} ({len(df[df['Month']==m])} données)", "value": m} 
                                     for m in sorted(df["Month"].unique())],
                            value=0,
                            clearable=False
                        )
                    ], style={"width": "45%", "display": "inline-block", "margin": "1%"}),
                    
                    html.Div([
                        html.Label("Plage horaire:", style={"fontWeight": "bold", "color": colors["text"], "marginBottom": "8px", "display": "block"}),
                        dcc.RangeSlider(
                            id="hour-range",
                            min=0,
                            max=23,
                            value=[0, 23],
                            marks={i: f"{i}h" for i in range(0, 24, 3)},
                            tooltip={"placement": "bottom", "always_visible": True}
                        )
                    ], style={"width": "45%", "display": "inline-block", "margin": "1%"}),
                ])
            ], style={
                "backgroundColor": "white",
                "padding": "25px",
                "marginBottom": "30px",
                "marginLeft": "20px",
                "marginRight": "20px",
                "borderRadius": "15px",
                "boxShadow": "0 4px 8px rgba(0,0,0,0.1)"
            }),

            # Graphiques avec interprétations
            html.Div([
                html.Div([
                    dcc.Graph(id="power-time-series"),
                    html.Div(id="interpretation-power", style={
                        "padding": "15px",
                        "backgroundColor": "#fff9e6",
                        "borderLeft": f"4px solid {colors['primary']}",
                        "marginTop": "10px",
                        "borderRadius": "5px"
                    })
                ], style={"width": "48%", "display": "inline-block", "padding": "10px", "verticalAlign": "top"}),

                html.Div([
                    dcc.Graph(id="irradiation-analysis"),
                    html.Div(id="interpretation-irradiation", style={
                        "padding": "15px",
                        "backgroundColor": "#fff4e6",
                        "borderLeft": f"4px solid {colors['secondary']}",
                        "marginTop": "10px",
                        "borderRadius": "5px"
                    })
                ], style={"width": "48%", "display": "inline-block", "padding": "10px", "verticalAlign": "top"}),
            ]),

            html.Div([
                html.Div([
                    dcc.Graph(id="temperature-comparison"),
                    html.Div(id="interpretation-temperature", style={
                        "padding": "15px",
                        "backgroundColor": "#fee",
                        "borderLeft": f"4px solid {colors['warning']}",
                        "marginTop": "10px",
                        "borderRadius": "5px"
                    })
                ], style={"width": "48%", "display": "inline-block", "padding": "10px", "verticalAlign": "top"}),

                html.Div([
                    dcc.Graph(id="power-comparison"),
                    html.Div(id="interpretation-dcac", style={
                        "padding": "15px",
                        "backgroundColor": "#e6f7ff",
                        "borderLeft": f"4px solid {colors['info']}",
                        "marginTop": "10px",
                        "borderRadius": "5px"
                    })
                ], style={"width": "48%", "display": "inline-block", "padding": "10px", "verticalAlign": "top"}),
            ]),

            html.Div([
                html.Div([
                    dcc.Graph(id="daily-yield-analysis"),
                    html.Div(id="interpretation-yield", style={
                        "padding": "15px",
                        "backgroundColor": "#f0fdf4",
                        "borderLeft": f"4px solid {colors['success']}",
                        "marginTop": "10px",
                        "borderRadius": "5px"
                    })
                ], style={"width": "48%", "display": "inline-block", "padding": "10px", "verticalAlign": "top"}),

                html.Div([
                    dcc.Graph(id="hourly-pattern"),
                    html.Div(id="interpretation-hourly", style={
                        "padding": "15px",
                        "backgroundColor": "#fef3e8",
                        "borderLeft": f"4px solid {colors['secondary']}",
                        "marginTop": "10px",
                        "borderRadius": "5px"
                    })
                ], style={"width": "48%", "display": "inline-block", "padding": "10px", "verticalAlign": "top"}),
            ]),

            html.Div([
                dcc.Graph(id="correlation-heatmap"),
                html.Div(id="interpretation-correlation", style={
                    "padding": "15px",
                    "backgroundColor": "#f3e8fe",
                    "borderLeft": "4px solid #9333EA",
                    "marginTop": "10px",
                    "borderRadius": "5px",
                    "marginLeft": "10px",
                    "marginRight": "10px"
                })
            ], style={"padding": "10px"}),

            # Footer
            html.Div([
                html.Hr(style={"margin": "20px 0"}),
                html.P(
                    "© 2025 Dashboard Énergie Solaire - Analyse en temps réel | Données actualisées",
                    style={
                        "textAlign": "center",
                        "color": colors["text"],
                        "padding": "20px",
                        "fontSize": "0.9rem"
                    }
                ),
                html.P("🏠 Retour à l'accueil", style={"textAlign": "center"}),
                html.Div([
                    html.A("← Accueil", href="/", style={
                        "display": "inline-block",
                        "padding": "10px 30px",
                        "backgroundColor": colors["primary"],
                        "color": "white",
                        "textDecoration": "none",
                        "borderRadius": "25px",
                        "fontWeight": "bold"
                    })
                ], style={"textAlign": "center", "marginBottom": "20px"})
            ], style={
                "backgroundColor": "white",
                "marginTop": "30px",
                "borderRadius": "10px",
                "marginLeft": "20px",
                "marginRight": "20px"
            })
        ]
    )

    # Callback principal
    @dash_app.callback(
        [
            Output("power-time-series", "figure"),
            Output("irradiation-analysis", "figure"),
            Output("temperature-comparison", "figure"),
            Output("power-comparison", "figure"),
            Output("daily-yield-analysis", "figure"),
            Output("hourly-pattern", "figure"),
            Output("correlation-heatmap", "figure"),
            Output("interpretation-power", "children"),
            Output("interpretation-irradiation", "children"),
            Output("interpretation-temperature", "children"),
            Output("interpretation-dcac", "children"),
            Output("interpretation-yield", "children"),
            Output("interpretation-hourly", "children"),
            Output("interpretation-correlation", "children"),
        ],
        [
            Input("month-filter", "value"),
            Input("hour-range", "value"),
        ]
    )
    def update_graphs(month_value, hour_range):
        # Filtrage des données
        filtered_df = df.copy()

        if month_value != 0:
            filtered_df = filtered_df[filtered_df["Month"] == month_value]

        filtered_df = filtered_df[
            (filtered_df["Hour"] >= hour_range[0]) &
            (filtered_df["Hour"] <= hour_range[1])
        ]

        # 1. Série temporelle DC/AC Power
        daily = filtered_df.groupby(filtered_df["DateTime"].dt.date).mean(numeric_only=True).reset_index()
        fig1 = px.line(
            daily,
            x="DateTime",
            y=["DC_Power", "AC_Power"],
            title="⚡ Évolution de la Production (DC/AC Power)",
            labels={"value": "Puissance (kW)", "DateTime": "Date", "variable": "Type"}
        )
        fig1.update_layout(plot_bgcolor="white", paper_bgcolor="white", hovermode="x unified")
        
        # Interprétation Power
        dc_mean = daily["DC_Power"].mean()
        ac_mean = daily["AC_Power"].mean()
        power_trend = "hausse" if daily["DC_Power"].iloc[-1] > daily["DC_Power"].iloc[0] else "baisse"
        interp_power = html.Div([
            html.H4("💡 Interprétation", style={"color": colors["primary"], "marginBottom": "10px"}),
            html.P([
                f"La production moyenne est de {dc_mean:.2f} kW (DC) et {ac_mean:.2f} kW (AC). ",
                f"La tendance globale est à la {power_trend}. ",
                "L'écart entre DC et AC représente les pertes de conversion (normal: 5-15%)."
            ], style={"fontSize": "0.95rem", "lineHeight": "1.6"})
        ])

        # 2. Analyse de l'irradiation par mois
        monthly_irr = filtered_df.groupby("Month")["Irradiation"].mean().reset_index()
        fig2 = px.bar(
            monthly_irr,
            x="Month",
            y="Irradiation",
            title="☀️ Irradiation Moyenne par Mois",
            color="Irradiation",
            color_continuous_scale="YlOrRd",
            labels={"Irradiation": "Irradiation", "Month": "Mois"}
        )
        fig2.update_layout(plot_bgcolor="white", paper_bgcolor="white")
        
        # Interprétation Irradiation
        month_max_irr = monthly_irr.loc[monthly_irr["Irradiation"].idxmax()]
        month_min_irr = monthly_irr.loc[monthly_irr["Irradiation"].idxmin()]
        interp_irradiation = html.Div([
            html.H4("💡 Interprétation", style={"color": colors["secondary"], "marginBottom": "10px"}),
            html.P([
                f"Le mois {int(month_max_irr['Month'])} a l'irradiation maximale ({month_max_irr['Irradiation']:.3f}), ",
                f"tandis que le mois {int(month_min_irr['Month'])} a la plus faible ({month_min_irr['Irradiation']:.3f}). ",
                "L'irradiation est directement liée à la production solaire."
            ], style={"fontSize": "0.95rem", "lineHeight": "1.6"})
        ])

        # 3. Comparaison des températures
        temp_monthly = filtered_df.groupby("Month")[["Ambient_Temperature", "Module_Temperature"]].mean().reset_index()
        fig3 = px.line(
            temp_monthly,
            x="Month",
            y=["Ambient_Temperature", "Module_Temperature"],
            title="🌡️ Évolution des Températures (Ambiante vs Module)",
            labels={"value": "Température (°C)", "Month": "Mois", "variable": "Type"}
        )
        fig3.update_layout(plot_bgcolor="white", paper_bgcolor="white", hovermode="x unified")
        
        # Interprétation Température
        temp_diff = temp_monthly["Module_Temperature"].mean() - temp_monthly["Ambient_Temperature"].mean()
        interp_temperature = html.Div([
            html.H4("💡 Interprétation", style={"color": colors["warning"], "marginBottom": "10px"}),
            html.P([
                f"Les modules sont en moyenne {abs(temp_diff):.1f}°C ",
                f"{'plus chauds' if temp_diff > 0 else 'plus froids'} que l'air ambiant. ",
                "Une température de module élevée (>45°C) réduit l'efficacité des panneaux."
            ], style={"fontSize": "0.95rem", "lineHeight": "1.6"})
        ])

        # 4. DC vs AC Power (Scatter)
        fig4 = px.scatter(
            filtered_df,
            x="DC_Power",
            y="AC_Power",
            color="Irradiation",
            title="🔌 Relation DC Power vs AC Power",
            color_continuous_scale="Viridis",
            labels={"DC_Power": "DC Power (kW)", "AC_Power": "AC Power (kW)"}
        )
        fig4.update_layout(plot_bgcolor="white", paper_bgcolor="white")
        
        # Interprétation DC/AC
        conversion_rate = (filtered_df["AC_Power"].sum() / filtered_df["DC_Power"].sum() * 100) if filtered_df["DC_Power"].sum() > 0 else 0
        interp_dcac = html.Div([
            html.H4("💡 Interprétation", style={"color": colors["info"], "marginBottom": "10px"}),
            html.P([
                f"Le taux de conversion moyen DC→AC est de {conversion_rate:.1f}%. ",
                "Un taux optimal se situe entre 85-95%. ",
                "Les pertes proviennent de l'onduleur et des câbles."
            ], style={"fontSize": "0.95rem", "lineHeight": "1.6"})
        ])

        # 5. Daily Yield
        daily_yield = filtered_df.groupby(filtered_df["DateTime"].dt.date)["Daily_Yield"].first().reset_index()
        fig5 = px.area(
            daily_yield,
            x="DateTime",
            y="Daily_Yield",
            title="📊 Rendement Quotidien (Daily Yield)",
            labels={"Daily_Yield": "Rendement (kWh)", "DateTime": "Date"}
        )
        fig5.update_traces(fillcolor="rgba(50, 205, 50, 0.3)", line_color="rgb(50, 205, 50)")
        fig5.update_layout(plot_bgcolor="white", paper_bgcolor="white")
        
        # Interprétation Yield
        avg_daily_yield = daily_yield["Daily_Yield"].mean()
        max_daily_yield = daily_yield["Daily_Yield"].max()
        interp_yield = html.Div([
            html.H4("💡 Interprétation", style={"color": colors["success"], "marginBottom": "10px"}),
            html.P([
                f"Le rendement quotidien moyen est de {avg_daily_yield:.2f} kWh, ",
                f"avec un pic à {max_daily_yield:.2f} kWh. ",
                "Ce KPI mesure la production journalière cumulée."
            ], style={"fontSize": "0.95rem", "lineHeight": "1.6"})
        ])

        # 6. Pattern horaire
        hourly = filtered_df.groupby("Hour")[["DC_Power", "Irradiation"]].mean().reset_index()
        fig6 = make_subplots(specs=[[{"secondary_y": True}]])
        
        fig6.add_trace(
            go.Bar(x=hourly["Hour"], y=hourly["DC_Power"], name="DC Power", marker_color=colors["primary"]),
            secondary_y=False
        )
        
        fig6.add_trace(
            go.Scatter(x=hourly["Hour"], y=hourly["Irradiation"], name="Irradiation", 
                      line=dict(color=colors["secondary"], width=3)),
            secondary_y=True
        )
        
        fig6.update_layout(
            title="⏰ Pattern Horaire de Production et Irradiation",
            plot_bgcolor="white",
            paper_bgcolor="white",
            hovermode="x unified"
        )
        fig6.update_xaxes(title_text="Heure")
        fig6.update_yaxes(title_text="DC Power (kW)", secondary_y=False)
        fig6.update_yaxes(title_text="Irradiation", secondary_y=True)
        
        # Interprétation Hourly
        peak_hour = hourly.loc[hourly["DC_Power"].idxmax(), "Hour"]
        interp_hourly = html.Div([
            html.H4("💡 Interprétation", style={"color": colors["secondary"], "marginBottom": "10px"}),
            html.P([
                f"Le pic de production se situe à {int(peak_hour)}h. ",
                "La production suit la courbe d'irradiation avec un léger décalage. ",
                "Les heures 10h-15h sont les plus productives."
            ], style={"fontSize": "0.95rem", "lineHeight": "1.6"})
        ])

        # 7. Corrélation
        corr = filtered_df[[
            "DC_Power", "AC_Power", "Ambient_Temperature",
            "Module_Temperature", "Irradiation"
        ]].corr()

        fig7 = go.Figure(go.Heatmap(
            z=corr.values,
            x=corr.columns,
            y=corr.columns,
            text=corr.values.round(2),
            texttemplate="%{text}",
            colorscale="RdBu",
            zmid=0
        ))
        fig7.update_layout(
            title="🔗 Matrice de Corrélation entre Variables",
            plot_bgcolor="white",
            paper_bgcolor="white"
        )
        
        # Interprétation Corrélation
        corr_dc_irr = corr.loc["DC_Power", "Irradiation"]
        corr_temp = corr.loc["Ambient_Temperature", "Module_Temperature"]
        interp_correlation = html.Div([
            html.H4("💡 Interprétation", style={"color": "#9333EA", "marginBottom": "10px"}),
            html.P([
                f"Forte corrélation DC Power ↔ Irradiation ({corr_dc_irr:.2f}): attendu et positif. ",
                f"Corrélation Temp. Ambiante ↔ Temp. Module ({corr_temp:.2f}): cohérent. ",
                "Les valeurs proches de ±1 indiquent une relation forte."
            ], style={"fontSize": "0.95rem", "lineHeight": "1.6"})
        ])

        return (
            fig1, fig2, fig3, fig4, fig5, fig6, fig7,
            interp_power, interp_irradiation, interp_temperature,
            interp_dcac, interp_yield, interp_hourly, interp_correlation
        )

    return dash_app