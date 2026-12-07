import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np


def create_patient_demographics_chart(data):
    """Create demographic charts for patients"""

    # Age distribution
    fig_age = px.histogram(data, x='age', nbins=20,
                           title='Age Distribution of Patients',
                           color_discrete_sequence=['#667eea'])
    fig_age.update_layout(bargap=0.1)

    # Gender distribution
    gender_counts = data['gender'].value_counts()
    fig_gender = px.pie(values=gender_counts.values, names=gender_counts.index,
                        title='Gender Distribution',
                        color_discrete_sequence=['#667eea', '#764ba2'])

    # DR stage distribution
    stage_counts = data['dr_stage'].value_counts().sort_index()
    fig_stages = px.bar(x=stage_counts.index, y=stage_counts.values,
                        title='DR Stage Distribution',
                        labels={'x': 'DR Stage', 'y': 'Count'},
                        color=stage_counts.values,
                        color_continuous_scale='Viridis')

    # Risk score distribution
    fig_risk = px.box(data, y='risk_score', title='Risk Score Distribution',
                      color_discrete_sequence=['#667eea'])

    return fig_age, fig_gender, fig_stages, fig_risk


def create_treatment_effectiveness_chart():
    """Create treatment effectiveness chart"""
    treatments = ['Laser Therapy', 'Anti-VEGF', 'Combination', 'Observation']
    effectiveness = [75, 82, 88, 45]
    confidence_interval = [5, 4, 3, 8]

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=treatments,
        y=effectiveness,
        error_y=dict(type='data', array=confidence_interval, visible=True),
        marker_color=['#667eea', '#764ba2', '#f39c12', '#95a5a6'],
        text=effectiveness,
        textposition='auto',
        name='Effectiveness'
    ))

    fig.update_layout(
        title='Treatment Effectiveness by Type',
        xaxis_title='Treatment Type',
        yaxis_title='Success Rate (%)',
        yaxis_range=[0, 100],
        showlegend=False,
        height=400
    )

    return fig


def create_progression_timeline():
    """Create progression timeline chart"""
    stages = ['No DR', 'Mild NPDR', 'Moderate NPDR', 'Severe NPDR', 'PDR']
    years = [0, 2, 4, 6, 8]
    probability = [100, 85, 60, 35, 15]

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=years,
        y=probability,
        mode='lines+markers',
        name='Progression Probability',
        line=dict(color='#e74c3c', width=3),
        marker=dict(size=10, color='#c0392b')
    ))

    fig.update_layout(
        title='Typical DR Progression Timeline',
        xaxis_title='Years Since Diagnosis',
        yaxis_title='No Progression Probability (%)',
        yaxis_range=[0, 100],
        hovermode='x unified',
        height=400
    )

    # Add annotations
    for i, (stage, year, prob) in enumerate(zip(stages, years, probability)):
        fig.add_annotation(
            x=year,
            y=prob,
            text=stage,
            showarrow=True,
            arrowhead=2,
            arrowsize=1,
            arrowwidth=2,
            arrowcolor='#636363',
            ax=0,
            ay=-30 if i % 2 == 0 else 30
        )

    return fig


def create_risk_heatmap(data):
    """Create risk factor correlation heatmap"""
    # Select relevant columns
    risk_factors = ['age', 'diabetes_duration', 'hba1c', 'bp_systolic', 'bp_diastolic', 'risk_score']
    corr_matrix = data[risk_factors].corr()

    fig = px.imshow(
        corr_matrix,
        text_auto=True,
        aspect="auto",
        color_continuous_scale='RdBu_r',
        title='Risk Factors Correlation Matrix',
        labels=dict(color="Correlation")
    )

    fig.update_layout(height=500)

    return fig


def create_patient_timeline(patient_data):
    """Create individual patient timeline chart"""
    dates = pd.date_range(start='2023-01-01', periods=6, freq='M')
    hba1c_values = np.random.uniform(6.5, 9.5, 6)
    risk_scores = np.random.uniform(20, 80, 6)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=dates,
        y=hba1c_values,
        name='HbA1c (%)',
        mode='lines+markers',
        line=dict(color='#e74c3c', width=2),
        yaxis='y'
    ))

    fig.add_trace(go.Scatter(
        x=dates,
        y=risk_scores,
        name='Risk Score',
        mode='lines+markers',
        line=dict(color='#3498db', width=2),
        yaxis='y2'
    ))

    fig.update_layout(
        title='Patient Progress Timeline',
        xaxis_title='Date',
        yaxis=dict(title='HbA1c (%)', side='left'),
        yaxis2=dict(title='Risk Score', side='right', overlaying='y'),
        hovermode='x unified',
        height=400
    )

    return fig


def create_comparison_chart(current_data, historical_data):
    """Create comparison chart between current and historical data"""
    metrics = ['HbA1c', 'BP Systolic', 'BP Diastolic', 'Risk Score']
    current_values = [7.5, 128, 82, 65]
    historical_values = [8.2, 135, 85, 72]

    fig = go.Figure()

    fig.add_trace(go.Bar(
        name='Current',
        x=metrics,
        y=current_values,
        marker_color='#667eea'
    ))

    fig.add_trace(go.Bar(
        name='Historical',
        x=metrics,
        y=historical_values,
        marker_color='#95a5a6'
    ))

    fig.update_layout(
        title='Patient Metrics Comparison',
        barmode='group',
        yaxis_title='Value',
        height=400
    )

    return fig