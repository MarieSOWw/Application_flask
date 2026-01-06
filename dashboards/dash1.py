import dash
from dash import html, dcc, callback, Input, Output
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def init_dash1(app):
    """
    Initialisation du Dashboard Assurance
    Analyse complète des données d'assurance avec KPIs et visualisations interactives
    """
    
    # Chargement et préparation des données
    df = pd.read_csv('data/assurance_data_1000.csv', sep=';')
    df['date_derniere_sinistre'] = pd.to_datetime(df['date_derniere_sinistre'])
    
    # Création de l'application Dash
    dash_app = dash.Dash(
        __name__, 
        server=app, 
        url_base_pathname="/dash1/",
        suppress_callback_exceptions=True
    )
    
    # Calcul des KPIs principaux
    total_assures = len(df)
    prime_moyenne = df['montant_prime'].mean()
    sinistres_total = df['nb_sinistres'].sum()
    montant_sinistres_total = df['montant_sinistres'].sum()
    age_moyen = df['age'].mean()
    
    # Palette de couleurs professionnelle
    colors = {
        'background': '#f8f9fa',
        'primary': '#FF6B35',
        'secondary': '#004E89',
        'success': '#2ECC71',
        'warning': '#F39C12',
        'danger': '#E74C3C',
        'text': '#2C3E50',
        'light': '#ECF0F1'
    }
    
    # Layout du dashboard
    dash_app.layout = html.Div(
        style={'backgroundColor': colors['background'], 'fontFamily': 'Arial, sans-serif', 'minHeight': '100vh'},
        children=[
            # En-tête professionnel
            html.Div([
                html.H1(
                    '🏢 Dashboard Assurance - Analyse Complète', 
                    style={
                        'textAlign': 'center',
                        'color': colors['primary'],
                        'padding': '30px',
                        'marginBottom': '0',
                        'fontSize': '2.5rem',
                        'fontWeight': '700'
                    }
                ),
                html.P(
                    'Analyse détaillée des données d\'assurance avec insights et KPIs', 
                    style={
                        'textAlign': 'center',
                        'color': colors['text'],
                        'fontSize': '1.2rem',
                        'marginTop': '0',
                        'paddingBottom': '20px'
                    }
                )
            ], style={
                'backgroundColor': 'white',
                'marginBottom': '30px',
                'boxShadow': '0 4px 6px rgba(0,0,0,0.1)',
                'borderRadius': '10px'
            }),
            
            # Section KPIs
            html.Div([
                # Total Assurés
                html.Div([
                    html.Div([
                        html.I(className='fas fa-users', style={'fontSize': '2.5rem', 'color': colors['primary'], 'marginBottom': '10px'}),
                        html.H4('👥 Total Assurés', style={'color': colors['text'], 'marginBottom': '10px', 'fontSize': '1rem'}),
                        html.H2(f"{total_assures:,}", style={'color': colors['primary'], 'margin': '0', 'fontSize': '2.5rem', 'fontWeight': '700'})
                    ], style={
                        'backgroundColor': 'white',
                        'padding': '25px',
                        'borderRadius': '15px',
                        'boxShadow': '0 8px 16px rgba(0,0,0,0.1)',
                        'textAlign': 'center',
                        'transition': 'transform 0.3s ease',
                        'height': '100%'
                    }),
                ], style={'width': '18%', 'display': 'inline-block', 'margin': '1%', 'verticalAlign': 'top'}),
                
                # Prime Moyenne
                html.Div([
                    html.Div([
                        html.I(className='fas fa-money-bill-wave', style={'fontSize': '2.5rem', 'color': colors['secondary'], 'marginBottom': '10px'}),
                        html.H4('💰 Prime Moyenne', style={'color': colors['text'], 'marginBottom': '10px', 'fontSize': '1rem'}),
                        html.H2(f"{prime_moyenne:,.0f} FCFA", style={'color': colors['secondary'], 'margin': '0', 'fontSize': '2rem', 'fontWeight': '700'})
                    ], style={
                        'backgroundColor': 'white',
                        'padding': '25px',
                        'borderRadius': '15px',
                        'boxShadow': '0 8px 16px rgba(0,0,0,0.1)',
                        'textAlign': 'center',
                        'height': '100%'
                    }),
                ], style={'width': '18%', 'display': 'inline-block', 'margin': '1%', 'verticalAlign': 'top'}),
                
                # Total Sinistres
                html.Div([
                    html.Div([
                        html.I(className='fas fa-exclamation-triangle', style={'fontSize': '2.5rem', 'color': colors['warning'], 'marginBottom': '10px'}),
                        html.H4('⚠️ Total Sinistres', style={'color': colors['text'], 'marginBottom': '10px', 'fontSize': '1rem'}),
                        html.H2(f"{int(sinistres_total)}", style={'color': colors['warning'], 'margin': '0', 'fontSize': '2.5rem', 'fontWeight': '700'})
                    ], style={
                        'backgroundColor': 'white',
                        'padding': '25px',
                        'borderRadius': '15px',
                        'boxShadow': '0 8px 16px rgba(0,0,0,0.1)',
                        'textAlign': 'center',
                        'height': '100%'
                    }),
                ], style={'width': '18%', 'display': 'inline-block', 'margin': '1%', 'verticalAlign': 'top'}),
                
                # Montant Sinistres
                html.Div([
                    html.Div([
                        html.I(className='fas fa-chart-line', style={'fontSize': '2.5rem', 'color': colors['success'], 'marginBottom': '10px'}),
                        html.H4('💸 Montant Sinistres', style={'color': colors['text'], 'marginBottom': '10px', 'fontSize': '1rem'}),
                        html.H2(f"{montant_sinistres_total/1e6:.2f}M", style={'color': colors['success'], 'margin': '0', 'fontSize': '2rem', 'fontWeight': '700'})
                    ], style={
                        'backgroundColor': 'white',
                        'padding': '25px',
                        'borderRadius': '15px',
                        'boxShadow': '0 8px 16px rgba(0,0,0,0.1)',
                        'textAlign': 'center',
                        'height': '100%'
                    }),
                ], style={'width': '18%', 'display': 'inline-block', 'margin': '1%', 'verticalAlign': 'top'}),
                
                # Âge Moyen
                html.Div([
                    html.Div([
                        html.I(className='fas fa-birthday-cake', style={'fontSize': '2.5rem', 'color': colors['danger'], 'marginBottom': '10px'}),
                        html.H4('🎂 Âge Moyen', style={'color': colors['text'], 'marginBottom': '10px', 'fontSize': '1rem'}),
                        html.H2(f"{age_moyen:.1f} ans", style={'color': colors['danger'], 'margin': '0', 'fontSize': '2.5rem', 'fontWeight': '700'})
                    ], style={
                        'backgroundColor': 'white',
                        'padding': '25px',
                        'borderRadius': '15px',
                        'boxShadow': '0 8px 16px rgba(0,0,0,0.1)',
                        'textAlign': 'center',
                        'height': '100%'
                    }),
                ], style={'width': '18%', 'display': 'inline-block', 'margin': '1%', 'verticalAlign': 'top'}),
            ], style={'marginBottom': '30px', 'padding': '0 20px'}),
            
            # Section Filtres
            html.Div([
                html.H3('🔍 Filtres d\'Analyse', style={'color': colors['text'], 'marginBottom': '20px', 'fontSize': '1.5rem'}),
                
                html.Div([
                    html.Div([
                        html.Label('Type d\'Assurance:', style={'fontWeight': 'bold', 'color': colors['text'], 'marginBottom': '8px', 'display': 'block'}),
                        dcc.Dropdown(
                            id='type-filter',
                            options=[{'label': 'Tous les types', 'value': 'all'}] + 
                                    [{'label': f'{t} ({len(df[df["type_assurance"]==t])} assurés)', 'value': t} for t in sorted(df['type_assurance'].unique())],
                            value='all',
                            style={'width': '100%'},
                            clearable=False
                        )
                    ], style={'width': '30%', 'display': 'inline-block', 'margin': '1%', 'verticalAlign': 'top'}),
                    
                    html.Div([
                        html.Label('Région:', style={'fontWeight': 'bold', 'color': colors['text'], 'marginBottom': '8px', 'display': 'block'}),
                        dcc.Dropdown(
                            id='region-filter',
                            options=[{'label': 'Toutes les régions', 'value': 'all'}] + 
                                    [{'label': f'{r} ({len(df[df["region"]==r])} assurés)', 'value': r} for r in sorted(df['region'].unique())],
                            value='all',
                            style={'width': '100%'},
                            clearable=False
                        )
                    ], style={'width': '30%', 'display': 'inline-block', 'margin': '1%', 'verticalAlign': 'top'}),
                    
                    html.Div([
                        html.Label('Sexe:', style={'fontWeight': 'bold', 'color': colors['text'], 'marginBottom': '8px', 'display': 'block'}),
                        dcc.Dropdown(
                            id='sexe-filter',
                            options=[{'label': 'Tous', 'value': 'all'}] + 
                                    [{'label': f'{s.capitalize()} ({len(df[df["sexe"]==s])} assurés)', 'value': s} for s in sorted(df['sexe'].unique())],
                            value='all',
                            style={'width': '100%'},
                            clearable=False
                        )
                    ], style={'width': '30%', 'display': 'inline-block', 'margin': '1%', 'verticalAlign': 'top'}),
                ]),
            ], style={
                'backgroundColor': 'white',
                'padding': '25px',
                'marginBottom': '30px',
                'marginLeft': '20px',
                'marginRight': '20px',
                'borderRadius': '15px',
                'boxShadow': '0 4px 8px rgba(0,0,0,0.1)'
            }),
            
            # Section Graphiques - Ligne 1
            html.Div([
                html.Div([
                    dcc.Graph(id='type-distribution'),
                    html.Div(id='interpretation-type', style={
                        'padding': '15px',
                        'backgroundColor': '#e8f4f8',
                        'borderLeft': f'4px solid {colors["primary"]}',
                        'marginTop': '10px',
                        'borderRadius': '5px'
                    })
                ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px', 'verticalAlign': 'top'}),
                
                html.Div([
                    dcc.Graph(id='region-analysis'),
                    html.Div(id='interpretation-region', style={
                        'padding': '15px',
                        'backgroundColor': '#e8f4f8',
                        'borderLeft': f'4px solid {colors["secondary"]}',
                        'marginTop': '10px',
                        'borderRadius': '5px'
                    })
                ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px', 'verticalAlign': 'top'}),
            ]),
            
            # Section Graphiques - Ligne 2
            html.Div([
                html.Div([
                    dcc.Graph(id='age-distribution'),
                    html.Div(id='interpretation-age', style={
                        'padding': '15px',
                        'backgroundColor': '#fff4e6',
                        'borderLeft': f'4px solid {colors["warning"]}',
                        'marginTop': '10px',
                        'borderRadius': '5px'
                    })
                ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px', 'verticalAlign': 'top'}),
                
                html.Div([
                    dcc.Graph(id='sinistres-analysis'),
                    html.Div(id='interpretation-sinistres', style={
                        'padding': '15px',
                        'backgroundColor': '#fee',
                        'borderLeft': f'4px solid {colors["danger"]}',
                        'marginTop': '10px',
                        'borderRadius': '5px'
                    })
                ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px', 'verticalAlign': 'top'}),
            ]),
            
            # Section Graphiques - Ligne 3
            html.Div([
                html.Div([
                    dcc.Graph(id='bonus-malus'),
                    html.Div(id='interpretation-bonus', style={
                        'padding': '15px',
                        'backgroundColor': '#f0fdf4',
                        'borderLeft': f'4px solid {colors["success"]}',
                        'marginTop': '10px',
                        'borderRadius': '5px'
                    })
                ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px', 'verticalAlign': 'top'}),
                
                html.Div([
                    dcc.Graph(id='prime-montant'),
                    html.Div(id='interpretation-prime', style={
                        'padding': '15px',
                        'backgroundColor': '#fef3e8',
                        'borderLeft': f'4px solid {colors["warning"]}',
                        'marginTop': '10px',
                        'borderRadius': '5px'
                    })
                ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px', 'verticalAlign': 'top'}),
            ]),
            
            # Footer
            html.Div([
                html.Hr(style={'margin': '20px 0'}),
                html.P(
                    '© 2025 Dashboard Assurance - Analyse de données professionnelle | Actualisé en temps réel', 
                    style={
                        'textAlign': 'center',
                        'color': colors['text'],
                        'padding': '20px',
                        'fontSize': '0.9rem'
                    }
                ),
                html.P(
                    '🏠 Retour à l\'accueil', 
                    style={'textAlign': 'center'}
                ),
                html.Div([
                    html.A('← Accueil', href='/', style={
                        'display': 'inline-block',
                        'padding': '10px 30px',
                        'backgroundColor': colors['primary'],
                        'color': 'white',
                        'textDecoration': 'none',
                        'borderRadius': '25px',
                        'fontWeight': 'bold',
                        'transition': 'all 0.3s ease'
                    })
                ], style={'textAlign': 'center', 'marginBottom': '20px'})
            ], style={'backgroundColor': 'white', 'marginTop': '30px', 'borderRadius': '10px', 'marginLeft': '20px', 'marginRight': '20px'})
        ]
    )
    
    # Callback principal pour mettre à jour tous les graphiques et interprétations
    @dash_app.callback(
        [
            Output('type-distribution', 'figure'),
            Output('region-analysis', 'figure'),
            Output('age-distribution', 'figure'),
            Output('sinistres-analysis', 'figure'),
            Output('bonus-malus', 'figure'),
            Output('prime-montant', 'figure'),
            Output('interpretation-type', 'children'),
            Output('interpretation-region', 'children'),
            Output('interpretation-age', 'children'),
            Output('interpretation-sinistres', 'children'),
            Output('interpretation-bonus', 'children'),
            Output('interpretation-prime', 'children')
        ],
        [
            Input('type-filter', 'value'),
            Input('region-filter', 'value'),
            Input('sexe-filter', 'value')
        ]
    )
    def update_graphs(type_value, region_value, sexe_value):
        # Filtrage des données
        filtered_df = df.copy()
        
        if type_value != 'all':
            filtered_df = filtered_df[filtered_df['type_assurance'] == type_value]
        if region_value != 'all':
            filtered_df = filtered_df[filtered_df['region'] == region_value]
        if sexe_value != 'all':
            filtered_df = filtered_df[filtered_df['sexe'] == sexe_value]
        
        # 1. Distribution par type d'assurance
        type_counts = filtered_df['type_assurance'].value_counts()
        fig1 = px.pie(
            values=type_counts.values, 
            names=type_counts.index,
            title='📊 Répartition par Type d\'Assurance',
            color_discrete_sequence=px.colors.qualitative.Set3,
            hole=0.4
        )
        fig1.update_traces(textposition='inside', textinfo='percent+label')
        fig1.update_layout(
            plot_bgcolor='white',
            paper_bgcolor='white',
            font={'size': 13},
            showlegend=True
        )
        
        # Interprétation Type
        type_dominant = type_counts.index[0]
        pct_dominant = (type_counts.values[0] / type_counts.sum() * 100)
        interp_type = html.Div([
            html.H4('💡 Interprétation', style={'color': colors['primary'], 'marginBottom': '10px'}),
            html.P([
                f"Le type d'assurance ",
                html.Strong(f"{type_dominant}"),
                f" domine avec {pct_dominant:.1f}% du portefeuille. ",
                f"Sur {len(filtered_df)} assurés analysés, {type_counts.values[0]} ont souscrit à ce type. "
                f"Cette distribution indique les préférences des clients et peut guider les stratégies commerciales."
            ], style={'fontSize': '0.95rem', 'lineHeight': '1.6'})
        ])
        
        # 2. Analyse par région (Primes et Sinistres)
        region_data = filtered_df.groupby('region').agg({
            'montant_prime': 'sum',
            'nb_sinistres': 'sum',
            'id_assure': 'count'
        }).reset_index()
        region_data.columns = ['region', 'montant_prime', 'nb_sinistres', 'nb_assures']
        
        fig2 = go.Figure(data=[
            go.Bar(
                name='Prime Totale (FCFA)', 
                x=region_data['region'], 
                y=region_data['montant_prime'],
                marker_color=colors['secondary'],
                yaxis='y',
                hovertemplate='<b>%{x}</b><br>Prime: %{y:,.0f} FCFA<extra></extra>'
            ),
            go.Bar(
                name='Nombre de Sinistres', 
                x=region_data['region'], 
                y=region_data['nb_sinistres'],
                marker_color=colors['warning'],
                yaxis='y2',
                hovertemplate='<b>%{x}</b><br>Sinistres: %{y}<extra></extra>'
            )
        ])
        fig2.update_layout(
            title='🗺️ Analyse Comparative par Région',
            barmode='group',
            plot_bgcolor='white',
            paper_bgcolor='white',
            yaxis=dict(title='Prime Totale (FCFA)', side='left'),
            yaxis2=dict(title='Nombre de Sinistres', side='right', overlaying='y'),
            legend=dict(x=0.01, y=0.99),
            hovermode='x unified'
        )
        
        # Interprétation Région
        region_max_prime = region_data.loc[region_data['montant_prime'].idxmax()]
        region_max_sinistres = region_data.loc[region_data['nb_sinistres'].idxmax()]
        interp_region = html.Div([
            html.H4('💡 Interprétation', style={'color': colors['secondary'], 'marginBottom': '10px'}),
            html.P([
                html.Strong(f"{region_max_prime['region']}"),
                f" génère le plus de primes ({region_max_prime['montant_prime']:,.0f} FCFA) avec {int(region_max_prime['nb_assures'])} assurés. ",
                html.Strong(f"{region_max_sinistres['region']}"),
                f" enregistre le plus de sinistres ({int(region_max_sinistres['nb_sinistres'])}). ",
                "Ces données permettent d'identifier les zones à fort potentiel et celles nécessitant une attention particulière."
            ], style={'fontSize': '0.95rem', 'lineHeight': '1.6'})
        ])
        
        # 3. Distribution par âge
        fig3 = px.histogram(
            filtered_df, 
            x='age', 
            nbins=30,
            title='👤 Distribution des Assurés par Âge',
            color_discrete_sequence=[colors['primary']],
            labels={'age': 'Âge', 'count': 'Nombre d\'assurés'}
        )
        fig3.update_layout(
            plot_bgcolor='white',
            paper_bgcolor='white',
            xaxis_title='Âge des assurés',
            yaxis_title='Nombre d\'assurés',
            showlegend=False
        )
        
        # Interprétation Âge
        age_moyen_filtre = filtered_df['age'].mean()
        age_median = filtered_df['age'].median()
        age_min = filtered_df['age'].min()
        age_max = filtered_df['age'].max()
        interp_age = html.Div([
            html.H4('💡 Interprétation', style={'color': colors['warning'], 'marginBottom': '10px'}),
            html.P([
                f"L'âge moyen des assurés est de {age_moyen_filtre:.1f} ans (médiane: {age_median:.0f} ans). ",
                f"La tranche d'âge s'étend de {age_min} à {age_max} ans. ",
                "Cette distribution démographique aide à adapter les offres d'assurance selon les profils d'âge et à anticiper les besoins futurs."
            ], style={'fontSize': '0.95rem', 'lineHeight': '1.6'})
        ])
        
        # 4. Analyse des sinistres par type
        sinistres_by_type = filtered_df.groupby('type_assurance').agg({
            'nb_sinistres': 'sum',
            'montant_sinistres': 'mean',
            'id_assure': 'count'
        }).reset_index()
        sinistres_by_type.columns = ['type_assurance', 'nb_sinistres', 'montant_moyen', 'nb_assures']
        
        fig4 = make_subplots(
            rows=1, cols=2,
            subplot_titles=('Nombre Total de Sinistres', 'Montant Moyen des Sinistres (FCFA)'),
            specs=[[{'type': 'bar'}, {'type': 'bar'}]]
        )
        
        fig4.add_trace(
            go.Bar(
                x=sinistres_by_type['type_assurance'], 
                y=sinistres_by_type['nb_sinistres'],
                marker_color=colors['warning'],
                name='Nb Sinistres',
                hovertemplate='<b>%{x}</b><br>Total: %{y} sinistres<extra></extra>'
            ),
            row=1, col=1
        )
        
        fig4.add_trace(
            go.Bar(
                x=sinistres_by_type['type_assurance'], 
                y=sinistres_by_type['montant_moyen'],
                marker_color=colors['success'],
                name='Montant Moyen',
                hovertemplate='<b>%{x}</b><br>Moyenne: %{y:,.0f} FCFA<extra></extra>'
            ),
            row=1, col=2
        )
        
        fig4.update_layout(
            title_text='⚠️ Analyse Détaillée des Sinistres par Type d\'Assurance',
            showlegend=False,
            plot_bgcolor='white',
            paper_bgcolor='white',
            hovermode='x'
        )
        
        # Interprétation Sinistres
        type_max_sinistres = sinistres_by_type.loc[sinistres_by_type['nb_sinistres'].idxmax()]
        type_max_montant = sinistres_by_type.loc[sinistres_by_type['montant_moyen'].idxmax()]
        interp_sinistres = html.Div([
            html.H4('💡 Interprétation', style={'color': colors['danger'], 'marginBottom': '10px'}),
            html.P([
                html.Strong(f"{type_max_sinistres['type_assurance']}"),
                f" enregistre le plus de sinistres ({int(type_max_sinistres['nb_sinistres'])}) tandis que ",
                html.Strong(f"{type_max_montant['type_assurance']}"),
                f" a le montant moyen le plus élevé ({type_max_montant['montant_moyen']:,.0f} FCFA). ",
                "Ces indicateurs sont cruciaux pour la gestion des risques et l'ajustement des primes."
            ], style={'fontSize': '0.95rem', 'lineHeight': '1.6'})
        ])
        
        # 5. Distribution Bonus/Malus par type
        fig5 = px.box(
            filtered_df, 
            x='type_assurance', 
            y='bonus_malus',
            title='📈 Distribution du Coefficient Bonus/Malus par Type',
            color='type_assurance',
            color_discrete_sequence=px.colors.qualitative.Pastel,
            labels={'bonus_malus': 'Coefficient Bonus/Malus', 'type_assurance': 'Type d\'assurance'}
        )
        fig5.update_layout(
            plot_bgcolor='white',
            paper_bgcolor='white',
            showlegend=False
        )
        fig5.add_hline(y=1.0, line_dash="dash", line_color="red", annotation_text="Neutre (1.0)")
        
        # Interprétation Bonus/Malus
        bonus_moyen = filtered_df['bonus_malus'].mean()
        pct_bonus = (filtered_df['bonus_malus'] < 1.0).sum() / len(filtered_df) * 100
        pct_malus = (filtered_df['bonus_malus'] > 1.0).sum() / len(filtered_df) * 100
        interp_bonus = html.Div([
            html.H4('💡 Interprétation', style={'color': colors['success'], 'marginBottom': '10px'}),
            html.P([
                f"Le coefficient moyen est de {bonus_moyen:.2f}. ",
                f"{pct_bonus:.1f}% des assurés bénéficient d'un bonus (< 1.0) tandis que {pct_malus:.1f}% ont un malus (> 1.0). ",
                "Un coefficient supérieur à 1.0 indique une sinistralité élevée, justifiant une augmentation de prime."
            ], style={'fontSize': '0.95rem', 'lineHeight': '1.6'})
        ])
        
        # 6. Relation Prime vs Montant Sinistres (Scatter)
        fig6 = px.scatter(
            filtered_df, 
            x='montant_prime', 
            y='montant_sinistres',
            color='type_assurance',
            size='nb_sinistres',
            title='💰 Relation entre Prime et Montant des Sinistres',
            color_discrete_sequence=px.colors.qualitative.Set2,
            hover_data=['age', 'region', 'bonus_malus'],
            labels={
                'montant_prime': 'Montant de la Prime (FCFA)',
                'montant_sinistres': 'Montant des Sinistres (FCFA)',
                'type_assurance': 'Type'
            }
        )
        fig6.update_layout(
            plot_bgcolor='white',
            paper_bgcolor='white'
        )
        
        # Interprétation Prime vs Sinistres
        correlation = filtered_df['montant_prime'].corr(filtered_df['montant_sinistres'])
        ratio_moyen = (filtered_df['montant_sinistres'] / filtered_df['montant_prime']).mean()
        interp_prime = html.Div([
            html.H4('💡 Interprétation', style={'color': colors['warning'], 'marginBottom': '10px'}),
            html.P([
                f"Corrélation entre prime et sinistres: {correlation:.2f}. ",
                f"Le ratio moyen sinistres/primes est de {ratio_moyen:.2f}. ",
                "Les points éloignés de la diagonale représentent des profils atypiques nécessitant une révision tarifaire. ",
                "Cette analyse permet d'optimiser la tarification et d'identifier les segments rentables."
            ], style={'fontSize': '0.95rem', 'lineHeight': '1.6'})
        ])
        
        return (fig1, fig2, fig3, fig4, fig5, fig6,
                interp_type, interp_region, interp_age, 
                interp_sinistres, interp_bonus, interp_prime)
    
    return dash_app