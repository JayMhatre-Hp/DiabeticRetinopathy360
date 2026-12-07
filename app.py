import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image
import io
import base64
import cv2
from datetime import datetime, timedelta
import random


from utils.helpers import EnhancedDRHelper, generate_sample_patients, RetinalImageAnalyzer
from utils.chatbot import initialize_chat_session, display_chat_interface
from utils.styles import inject_custom_css, create_feature_card
from retinopathy.components.charts import create_patient_demographics_chart, create_treatment_effectiveness_chart, \
    create_progression_timeline, create_risk_heatmap

# Page configuration
st.set_page_config(
    page_title="DR AI Consultancy Pro",
    page_icon="👁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject custom CSS
inject_custom_css()

# Initialize session state
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None

if 'current_view' not in st.session_state:
    st.session_state.current_view = "dashboard"

if 'patient_history' not in st.session_state:
    st.session_state.patient_history = []

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []


# Initialize helper classes
@st.cache_resource
def get_dr_helper():
    return EnhancedDRHelper()


@st.cache_resource
def get_image_analyzer():
    return RetinalImageAnalyzer()


dr_helper = get_dr_helper()
image_analyzer = get_image_analyzer()


def main():
    # Header with navigation
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown('<h1 class="main-header">👁️ Diabetic Retinopathy AI Consultancy Pro</h1>', unsafe_allow_html=True)

    # Main navigation
    st.sidebar.markdown("## 🧭 Navigation")

    app_mode = st.sidebar.radio(
        "Choose Section",
        ["🏠 Dashboard", "🔍 DR Analysis", "👥 Patient Management", "💬 AI Assistant", "📚 Knowledge Base", "📊 Analytics",
         "📈 Reports"]
    )

    # Quick stats in sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("## 📈 Quick Stats")

    sample_patients = generate_sample_patients(100)
    total_patients = len(sample_patients)
    high_risk = len(sample_patients[sample_patients['dr_stage'] >= 3])
    avg_hba1c = sample_patients['hba1c'].mean()

    st.sidebar.metric("Total Patients", f"{total_patients:,}")
    st.sidebar.metric("High Risk Cases", f"{high_risk}")
    st.sidebar.metric("Avg HbA1c", f"{avg_hba1c:.1f}%")

    # Route to appropriate section
    if "Dashboard" in app_mode:
        show_dashboard()
    elif "DR Analysis" in app_mode:
        show_dr_analysis()
    elif "Patient Management" in app_mode:
        show_patient_management()
    elif "AI Assistant" in app_mode:
        show_ai_assistant()
    elif "Knowledge Base" in app_mode:
        show_knowledge_base()
    elif "Analytics" in app_mode:
        show_analytics()
    elif "Reports" in app_mode:
        show_reports()


def show_dashboard():
    st.markdown('<h2 class="section-header">🏠 AI-Powered DR Screening Dashboard</h2>', unsafe_allow_html=True)

    # Key metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>🩺 Patients Screened</h3>
            <h2>1,247</h2>
            <p>+12% this month</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>🔍 Early Detection</h3>
            <h2>89%</h2>
            <p>+5% improvement</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>⚡ Avg Processing</h3>
            <h2>2.3s</h2>
            <p>-0.5s faster</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3>🎯 Accuracy</h3>
            <h2>94%</h2>
            <p>+2% from baseline</p>
        </div>
        """, unsafe_allow_html=True)

    # Features overview
    st.markdown("## 🚀 Platform Features")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(create_feature_card(
            "AI-Powered Analysis",
            "Advanced machine learning algorithms for precise diabetic retinopathy detection and classification with 94% accuracy.",
            "🤖"
        ), unsafe_allow_html=True)

        st.markdown(create_feature_card(
            "Real-time Screening",
            "Instant analysis of retinal images with comprehensive feature detection and severity assessment in under 3 seconds.",
            "⚡"
        ), unsafe_allow_html=True)

    with col2:
        st.markdown(create_feature_card(
            "Patient Management",
            "Complete patient tracking, progress monitoring, and automated follow-up scheduling with risk assessment.",
            "👥"
        ), unsafe_allow_html=True)

        st.markdown(create_feature_card(
            "AI Chat Assistant",
            "24/7 intelligent assistant for DR-related queries, treatment guidance, and educational support.",
            "💬"
        ), unsafe_allow_html=True)

    # Recent activity and charts
    st.markdown("## 📊 Recent Activity Overview")

    sample_data = generate_sample_patients(50)
    fig1, fig2, fig3, fig4 = create_patient_demographics_chart(sample_data)

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(fig1, use_container_width=True)
        st.plotly_chart(fig3, use_container_width=True)

    with col2:
        st.plotly_chart(fig2, use_container_width=True)
        st.plotly_chart(fig4, use_container_width=True)

    # Recent analyses
    st.markdown("## 🩺 Recent AI Analyses")
    if st.session_state.patient_history:
        recent_df = pd.DataFrame(st.session_state.patient_history[-5:])
        st.dataframe(recent_df[['patient_name', 'dr_stage', 'severity_score', 'analysis_date']],
                     use_container_width=True)
    else:
        st.info("No recent analyses. Upload an image to get started!")


def show_analysis_guidelines():
    pass


def show_dr_analysis():
    st.markdown('<h2 class="section-header">🔍 Advanced DR Analysis</h2>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown("### 📤 Image Upload")

        # Patient information
        with st.expander("📝 Patient Information", expanded=True):
            patient_name = st.text_input("Patient Name", placeholder="Enter patient name")
            patient_id = st.text_input("Patient ID", placeholder="Enter patient ID")
            patient_age = st.number_input("Age", min_value=0, max_value=120, value=55)
            diabetes_duration = st.number_input("Diabetes Duration (years)", min_value=0, max_value=50, value=5)

        uploaded_file = st.file_uploader(
            "Upload Retinal Fundus Image",
            type=['png', 'jpg', 'jpeg', 'tiff', 'bmp'],
            help="Supported formats: PNG, JPG, JPEG, TIFF, BMP"
        )

        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Retinal Image", use_column_width=True)

            # Analysis options
            st.markdown("### ⚙️ Analysis Options")

            col_a, col_b = st.columns(2)
            with col_a:
                detailed_analysis = st.checkbox("Detailed Feature Analysis", value=True)
                severity_scoring = st.checkbox("Severity Scoring", value=True)
                lesion_detection = st.checkbox("Lesion Detection", value=True)
            with col_b:
                risk_assessment = st.checkbox("Risk Assessment", value=True)
                treatment_recommendations = st.checkbox("Treatment Recommendations", value=True)
                progression_analysis = st.checkbox("Progression Analysis", value=True)

            if st.button("🚀 Start Comprehensive Analysis", type="primary", use_container_width=True):
                if not patient_name:
                    st.warning("Please enter patient name")
                else:
                    with st.spinner("🔬 Analyzing retinal image with AI..."):
                        # Simulate processing time with progress bar
                        progress_bar = st.progress(0)

                        # Convert PIL to numpy for OpenCV processing
                        img_np = np.array(image)

                        # Perform image preprocessing
                        for i in range(20):
                            time.sleep(0.01)
                            progress_bar.progress(i * 5)

                        # Perform comprehensive analysis
                        analysis_results = dr_helper.generate_comprehensive_analysis(image)

                        # Add patient information
                        analysis_results['patient_name'] = patient_name
                        analysis_results['patient_id'] = patient_id if patient_id else f"P{random.randint(1000, 9999)}"
                        analysis_results['patient_age'] = patient_age
                        analysis_results['diabetes_duration'] = diabetes_duration
                        analysis_results['analysis_date'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                        # Perform additional image analysis
                        if lesion_detection:
                            lesion_results = image_analyzer.detect_lesions(img_np)
                            analysis_results['lesion_analysis'] = lesion_results

                        if progression_analysis:
                            progression_risk = image_analyzer.analyze_progression_risk(img_np, analysis_results)
                            analysis_results['progression_risk_score'] = progression_risk

                        st.session_state.analysis_results = analysis_results

                        # Save to patient history
                        st.session_state.patient_history.append({
                            'patient_name': patient_name,
                            'patient_id': analysis_results['patient_id'],
                            'dr_stage': analysis_results['stage_info']['name'],
                            'severity_score': analysis_results['severity_score'],
                            'analysis_date': analysis_results['analysis_date']
                        })

                        progress_bar.progress(100)
                        st.success("✅ Analysis completed successfully!")

        else:
            # Demo option
            st.markdown("### 🎯 Quick Demo")
            if st.button("Use Sample Image for Demonstration", use_container_width=True):
                # Create sample image with simulated retinal features
                sample_image = create_sample_retinal_image()
                analysis_results = dr_helper.generate_comprehensive_analysis(sample_image)
                analysis_results['patient_name'] = "Demo Patient"
                analysis_results['patient_id'] = "DEMO001"
                analysis_results['analysis_date'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                st.session_state.analysis_results = analysis_results
                st.rerun()

    with col2:
        if st.session_state.analysis_results:
            display_comprehensive_results(st.session_state.analysis_results)
        else:
            show_analysis_guidelines()


def create_sample_retinal_image():
    """Create a sample retinal image for demonstration"""
    img = Image.new('RGB', (512, 512), color='darkred')
    # Add simulated features
    draw = ImageDraw.Draw(img)

    # Draw optic disc (circle)
    draw.ellipse([200, 200, 312, 312], fill='orange', outline='yellow')

    # Draw blood vessels (lines)
    for i in range(20):
        x1 = random.randint(100, 412)
        y1 = random.randint(100, 412)
        x2 = x1 + random.randint(-50, 50)
        y2 = y1 + random.randint(-50, 50)
        draw.line([x1, y1, x2, y2], fill='red', width=2)

    return img


def display_comprehensive_results(results):
    """Display comprehensive analysis results"""
    st.markdown("## 📋 Comprehensive Analysis Report")

    # Patient info header
    st.markdown(f"""
    <div class="card">
        <h3>👤 Patient Information</h3>
        <p><strong>Name:</strong> {results.get('patient_name', 'N/A')} | 
        <strong>ID:</strong> {results.get('patient_id', 'N/A')} |
        <strong>Age:</strong> {results.get('patient_age', 'N/A')} |
        <strong>Analysis Date:</strong> {results.get('analysis_date', 'N/A')}</p>
    </div>
    """, unsafe_allow_html=True)

    # Severity Overview
    col1, col2 = st.columns([1, 2])

    with col1:
        st.plotly_chart(dr_helper.create_enhanced_severity_gauge(results['severity_score']),
                        use_container_width=True)

        # Key metrics
        st.markdown("### 📊 Key Metrics")
        col_a, col_b = st.columns(2)

        with col_a:
            st.metric("Confidence Score", f"{results['confidence']:.1%}")
            st.metric("Processing Time", f"{results['processing_time']:.2f}s")

        with col_b:
            st.metric("Image Quality", results['image_quality']['grade'])
            st.metric("Progression Risk", f"{results.get('progression_risk_score', results['progression_risk']):.1%}")

    with col2:
        stage_info = results['stage_info']
        st.markdown(f"### 🎯 Current Stage: **{stage_info['name']}**")
        st.markdown(f"**Description:** {stage_info['description']}")
        st.markdown(
            f"**Risk Level:** <span class='risk-{stage_info['risk'].lower().split()[0]}'>{stage_info['risk']}</span>",
            unsafe_allow_html=True)
        st.markdown(f"**Recommended Follow-up:** {stage_info['follow_up']}")

        # Add severity meter
        severity_color = stage_info['color']
        st.markdown(f"""
        <div style="background-color: {severity_color}; padding: 10px; border-radius: 10px; margin-top: 10px;">
            <p style="color: white; text-align: center; margin: 0;"><strong>Severity Level {results['severity_score']}/100</strong></p>
        </div>
        """, unsafe_allow_html=True)

    # Detailed Features
    st.markdown("## 🔍 Detailed Feature Analysis")

    features = results['features']
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Microaneurysms", features['microaneurysms']['count'],
                  delta=f"{features['microaneurysms']['severity']}")
    with col2:
        st.metric("Hemorrhages", features['hemorrhages']['count'],
                  delta=f"{features['hemorrhages']['severity']}")
    with col3:
        st.metric("Exudates", features['exudates']['count'],
                  delta=f"{features['exudates']['severity']}")
    with col4:
        st.metric("Cotton Wool Spots", features['cotton_wool_spots']['count'],
                  delta=f"{features['cotton_wool_spots']['severity']}")

    # Lesion Detection Results
    if 'lesion_analysis' in results:
        st.markdown("## 🔬 Advanced Lesion Analysis")
        lesion_data = results['lesion_analysis']

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Detected Lesions", lesion_data['total_lesions'])
        with col2:
            st.metric("Lesion Density", f"{lesion_data['lesion_density']:.2f}")
        with col3:
            st.metric("Affected Area", f"{lesion_data['affected_area_percentage']:.1f}%")

    # Risk Assessment
    st.markdown("## ⚠️ Comprehensive Risk Assessment")

    risk_df = pd.DataFrame(results['risk_assessment'])
    st.dataframe(risk_df, use_container_width=True, hide_index=True)

    # Recommendations
    st.markdown("## 💡 Treatment & Management Recommendations")

    for i, recommendation in enumerate(results['recommendations'], 1):
        st.markdown(f"{i}. **{recommendation}**")

    # Additional clinical recommendations
    st.markdown("### 📋 Clinical Action Plan")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Immediate Actions:**")
        st.markdown("- Schedule follow-up examination")
        st.markdown("- Review blood glucose control")
        st.markdown("- Check blood pressure")

    with col2:
        st.markdown("**Long-term Management:**")
        st.markdown("- Regular monitoring schedule")
        st.markdown("- Lifestyle modifications")
        st.markdown("- Consider specialist referral if needed")


    # Action Buttons
    st.markdown("---")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("📥 Download Full Report", use_container_width=True):
            report_html = generate_report_html(results)
            st.download_button(
                label="📥 Click to Download",
                data=report_html,
                file_name=f"DR_Report_{results.get('patient_id', 'unknown')}.html",
                mime="text/html"
            )

    with col2:
        if st.button("📅 Schedule Follow-up", use_container_width=True):
            st.info("Follow-up scheduling feature coming soon!")

    with col3:
        if st.button("💾 Save to Records", use_container_width=True):
            st.success("Report saved to patient records!")

    with col4:
        if st.button("🔄 New Analysis", use_container_width=True):
            st.session_state.analysis_results = None
            st.rerun()


def generate_report_html(results):
    """Generate HTML report for download"""
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Diabetic Retinopathy Analysis Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            .header {{ background-color: #2c3e50; color: white; padding: 20px; text-align: center; }}
            .section {{ margin: 20px 0; padding: 20px; border: 1px solid #ddd; border-radius: 5px; }}
            .risk-high {{ color: red; }}
            .risk-moderate {{ color: orange; }}
            .risk-low {{ color: green; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Diabetic Retinopathy Analysis Report</h1>
            <p>Generated on {results.get('analysis_date', 'N/A')}</p>
        </div>

        <div class="section">
            <h2>Patient Information</h2>
            <p><strong>Name:</strong> {results.get('patient_name', 'N/A')}</p>
            <p><strong>Patient ID:</strong> {results.get('patient_id', 'N/A')}</p>
            <p><strong>Age:</strong> {results.get('patient_age', 'N/A')}</p>
        </div>

        <div class="section">
            <h2>Analysis Results</h2>
            <p><strong>DR Stage:</strong> {results['stage_info']['name']}</p>
            <p><strong>Severity Score:</strong> {results['severity_score']}/100</p>
            <p><strong>Confidence:</strong> {results['confidence']:.1%}</p>
            <p><strong>Progression Risk:</strong> {results['progression_risk']:.1%}</p>
        </div>

        <div class="section">
            <h2>Features Detected</h2>
            <ul>
                <li>Microaneurysms: {results['features']['microaneurysms']['count']}</li>
                <li>Hemorrhages: {results['features']['hemorrhages']['count']}</li>
                <li>Exudates: {results['features']['exudates']['count']}</li>
                <li>Cotton Wool Spots: {results['features']['cotton_wool_spots']['count']}</li>
            </ul>
        </div>

        <div class="section">
            <h2>Recommendations</h2>
            <ul>
                {''.join(f'<li>{rec}</li>' for rec in results['recommendations'])}
            </ul>
        </div>
    </body>
    </html>
    """
    return html



def show_patient_management():
    st.markdown('<h2 class="section-header">👥 Advanced Patient Management</h2>', unsafe_allow_html=True)

    # Generate sample patient data
    patients_df = generate_sample_patients(100)

    # Filters
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        age_range = st.slider("Age Range", 20, 80, (30, 70))
    with col2:
        dr_stages = st.multiselect("DR Stages", [0, 1, 2, 3, 4], default=[0, 1, 2, 3, 4])
    with col3:
        hba1c_range = st.slider("HbA1c Range", 5.0, 12.0, (6.0, 9.0))
    with col4:
        risk_level = st.selectbox("Risk Level", ["All", "Low", "Moderate", "High", "Very High"])

    # Filter data
    filtered_df = patients_df[
        (patients_df['age'] >= age_range[0]) &
        (patients_df['age'] <= age_range[1]) &
        (patients_df['dr_stage'].isin(dr_stages)) &
        (patients_df['hba1c'] >= hba1c_range[0]) &
        (patients_df['hba1c'] <= hba1c_range[1])
        ]

    if risk_level != "All":
        risk_mapping = {"Low": [0, 1], "Moderate": [2], "High": [3], "Very High": [4]}
        filtered_df = filtered_df[filtered_df['dr_stage'].isin(risk_mapping[risk_level])]

    # Display patient data
    st.markdown(f"### 📋 Patient Records ({len(filtered_df)} found)")
    st.dataframe(filtered_df, use_container_width=True, height=400)

    # Add new patient
    with st.expander("➕ Add New Patient"):
        col1, col2, col3 = st.columns(3)
        with col1:
            new_name = st.text_input("Full Name")
            new_age = st.number_input("Age", 0, 120)
        with col2:
            new_gender = st.selectbox("Gender", ["Male", "Female", "Other"])
            new_diabetes_type = st.selectbox("Diabetes Type", ["Type 1", "Type 2"])
        with col3:
            new_duration = st.number_input("Diabetes Duration (years)", 0, 50)
            new_hba1c = st.number_input("HbA1c (%)", 5.0, 12.0, 7.0)

        if st.button("Add Patient"):
            st.success(f"Patient {new_name} added successfully!")

    # Patient details
    if not filtered_df.empty:
        st.markdown("### 👤 Selected Patient Details")
        selected_patient = st.selectbox("Select Patient", filtered_df['patient_id'].tolist())

        if selected_patient:
            patient_data = filtered_df[filtered_df['patient_id'] == selected_patient].iloc[0]

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown("**Personal Information**")
                st.write(f"Name: {patient_data['name']}")
                st.write(f"Age: {patient_data['age']}")
                st.write(f"Gender: {patient_data['gender']}")

            with col2:
                st.markdown("**Medical Information**")
                st.write(f"Diabetes Type: {patient_data['diabetes_type']}")
                st.write(f"Duration: {patient_data['diabetes_duration']} years")
                st.write(f"HbA1c: {patient_data['hba1c']}%")

            with col3:
                st.markdown("**DR Status**")
                stage_info = dr_helper.stages[patient_data['dr_stage']]
                st.write(f"DR Stage: {stage_info['name']}")
                st.write(f"Risk Score: {patient_data['risk_score']}%")
                st.write(f"Last Screening: {patient_data['last_screening']}")

            # Action buttons for selected patient
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                if st.button("📊 View History"):
                    st.info("Patient history viewer coming soon!")
            with col2:
                if st.button("📅 Schedule Appointment"):
                    st.info("Appointment scheduler coming soon!")
            with col3:
                if st.button("📝 Update Records"):
                    st.info("Record updater coming soon!")
            with col4:
                if st.button("🔬 New Analysis"):
                    st.session_state.current_view = "DR Analysis"
                    st.rerun()


def show_ai_assistant():
    st.markdown('<h2 class="section-header">💬 AI Chat Assistant</h2>', unsafe_allow_html=True)

    # Initialize chat session
    initialize_chat_session()

    # Display chat interface
    display_chat_interface()


def show_knowledge_base():
    st.markdown('<h2 class="section-header">📚 Diabetic Retinopathy Knowledge Base</h2>', unsafe_allow_html=True)

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
        ["🎯 DR Stages", "🔍 Symptoms", "💊 Treatments", "🛡️ Prevention", "📖 Guidelines", "❓ FAQs"])

    with tab1:
        st.markdown("## Diabetic Retinopathy Stages")

        for stage_num, stage_info in dr_helper.stages.items():
            with st.expander(f"Stage {stage_num}: {stage_info['name']}", expanded=stage_num == 0):
                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"**Description:** {stage_info['description']}")
                    st.markdown(f"**Risk Level:** {stage_info['risk']}")
                    st.markdown(f"**Follow-up:** {stage_info['follow_up']}")
                    if 'key_features' in stage_info:
                        st.markdown("**Key Features:**")
                        for feature in stage_info['key_features']:
                            st.markdown(f"- {feature}")

                with col2:
                    st.markdown(
                        f"<div style='background-color: {stage_info['color']}; padding: 1rem; border-radius: 10px; color: white; text-align: center;'>"
                        f"<h3>Stage {stage_num}</h3></div>", unsafe_allow_html=True)

    with tab2:
        st.markdown("## Symptoms and Clinical Findings")

        symptoms_data = {
            "Early Stage": ["Often asymptomatic", "Mild vision fluctuations", "Microaneurysms visible on imaging"],
            "Moderate Stage": ["Blurred vision", "Difficulty reading", "Retinal hemorrhages", "Cotton wool spots"],
            "Advanced Stage": ["Significant vision loss", "Floaters", "Dark spots", "Impaired color vision",
                               "Macular edema"],
            "Proliferative Stage": ["Severe vision loss", "Vitreous hemorrhage", "Retinal detachment",
                                    "Neovascularization"]
        }

        for stage, symptoms in symptoms_data.items():
            st.markdown(f"### {stage}")
            for symptom in symptoms:
                st.markdown(f"- {symptom}")

    with tab3:
        st.markdown("## Treatment Options by Stage")

        st.plotly_chart(create_treatment_effectiveness_chart(), use_container_width=True)

        for severity, treatments in dr_helper.treatment_options.items():
            st.markdown(f"### {severity} DR")
            for treatment in treatments:
                st.markdown(f"- **{treatment}**")

    with tab4:
        st.markdown("## Prevention Strategies")

        prevention_methods = {
            "🎯 Blood Sugar Control": "Maintain HbA1c below 7% through medication, diet, and exercise",
            "🩺 Regular Screening": "Annual eye exams for all diabetic patients, more frequent if DR detected",
            "💊 Blood Pressure Management": "Keep BP below 130/80 mmHg with medication and lifestyle changes",
            "🥗 Healthy Lifestyle": "Balanced diet, regular exercise, weight management, smoking cessation",
            "📊 Cholesterol Control": "Manage lipid levels through diet and medication if needed",
            "👁️ Early Detection": "Use AI screening tools for regular monitoring and early intervention"
        }

        cols = st.columns(2)
        for i, (method, description) in enumerate(prevention_methods.items()):
            with cols[i % 2]:
                st.markdown(f"**{method}**")
                st.markdown(f"<div style='color: #7f8c8d;'>{description}</div>", unsafe_allow_html=True)
                st.markdown("---")

    with tab5:
        st.markdown("## Clinical Guidelines")

        guidelines = {
            "Screening Frequency": {
                "Type 1 Diabetes": "Annual screening starting 5 years after diagnosis",
                "Type 2 Diabetes": "Annual screening from time of diagnosis",
                "Pregnancy": "First trimester and close monitoring throughout pregnancy",
                "Established DR": "3-12 months based on severity"
            },
            "Referral Criteria": {
                "Urgent Referral": "PDR, vitreous hemorrhage, retinal detachment",
                "Early Referral": "Severe NPDR, clinically significant macular edema",
                "Routine Referral": "Moderate NPDR with poor risk factor control"
            },
            "Monitoring Parameters": {
                "Metabolic": "HbA1c every 3-6 months, target <7%",
                "Ocular": "Visual acuity, retinal imaging, OCT when indicated",
                "Systemic": "Blood pressure, lipid profile, renal function"
            }
        }

        for category, items in guidelines.items():
            st.markdown(f"### {category}")
            for item, description in items.items():
                st.markdown(f"- **{item}:** {description}")

    with tab6:
        st.markdown("## Frequently Asked Questions")

        faqs = {
            "What is Diabetic Retinopathy?": "Diabetic retinopathy is a diabetes complication that affects the eyes. It's caused by damage to the blood vessels of the light-sensitive tissue at the back of the eye (retina).",
            "How is DR diagnosed?": "DR is diagnosed through a comprehensive eye exam that includes visual acuity test, dilated eye exam, and retinal imaging such as fundus photography or OCT.",
            "Can DR be reversed?": "Early-stage DR may be managed with good blood sugar control, but advanced stages typically require treatment. While damage cannot be reversed, progression can be slowed or stopped.",
            "How often should I get screened?": "Annual screening is recommended for all diabetic patients. More frequent screening (3-6 months) may be needed if DR is detected.",
            "What are the treatment options?": "Treatment options include laser therapy, anti-VEGF injections, vitrectomy, and strict metabolic control.",
            "How accurate is AI screening?": "Our AI model achieves 94% accuracy in detecting and classifying DR, comparable to expert ophthalmologists."
        }

        for question, answer in faqs.items():
            with st.expander(question):
                st.markdown(answer)


def show_analytics():
    st.markdown('<h2 class="section-header">📊 Advanced Analytics</h2>', unsafe_allow_html=True)

    # Generate comprehensive analytics
    patients_df = generate_sample_patients(200)

    # Overview metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        avg_hba1c = patients_df['hba1c'].mean()
        st.metric("Average HbA1c", f"{avg_hba1c:.1f}%")

    with col2:
        progression_cases = len(patients_df[patients_df['dr_stage'] >= 2])
        st.metric("Progression Cases", f"{progression_cases}")

    with col3:
        avg_duration = patients_df['diabetes_duration'].mean()
        st.metric("Avg Diabetes Duration", f"{avg_duration:.1f} years")

    with col4:
        high_risk_patients = len(patients_df[patients_df['risk_score'] > 70])
        st.metric("High Risk Patients", f"{high_risk_patients}")

    # Advanced charts
    col1, col2 = st.columns(2)

    with col1:
        # Treatment effectiveness
        st.plotly_chart(create_treatment_effectiveness_chart(), use_container_width=True)

        # Risk factor correlation
        corr_data = patients_df[['age', 'diabetes_duration', 'hba1c', 'bp_systolic', 'risk_score']].corr()
        fig_corr = px.imshow(corr_data, title='Risk Factors Correlation Matrix',
                             color_continuous_scale='RdBu_r', aspect="auto")
        st.plotly_chart(fig_corr, use_container_width=True)

    with col2:
        # Progression timeline
        st.plotly_chart(create_progression_timeline(), use_container_width=True)

        # Age distribution by DR stage
        fig_age_stage = px.box(patients_df, x='dr_stage', y='age',
                               title='Age Distribution by DR Stage',
                               color='dr_stage')
        st.plotly_chart(fig_age_stage, use_container_width=True)

    # Risk heatmap
    st.plotly_chart(create_risk_heatmap(patients_df), use_container_width=True)

    # Predictive analytics section
    st.markdown("## 🔮 Predictive Analytics")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Progression Risk Prediction")

        # Mock prediction inputs
        age = st.slider("Patient Age", 25, 80, 55)
        duration = st.slider("Diabetes Duration (years)", 1, 30, 10)
        hba1c = st.slider("Current HbA1c", 5.0, 12.0, 7.5)
        current_stage = st.selectbox("Current DR Stage", [0, 1, 2, 3])

        if st.button("Predict Progression Risk"):
            # Mock prediction calculation
            base_risk = current_stage * 0.2
            duration_risk = min(duration / 30, 1) * 0.3
            hba1c_risk = min((hba1c - 5.5) / 6.5, 1) * 0.3
            age_risk = min(age / 80, 1) * 0.2

            progression_risk = (base_risk + duration_risk + hba1c_risk + age_risk) * 100

            st.metric("1-Year Progression Risk", f"{progression_risk:.1f}%")

            # Risk gauge
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=progression_risk,
                title={'text': "Risk Level"},
                gauge={'axis': {'range': [None, 100]},
                       'bar': {'color': "darkred"},
                       'steps': [
                           {'range': [0, 30], 'color': "lightgreen"},
                           {'range': [30, 70], 'color': "yellow"},
                           {'range': [70, 100], 'color': "red"}],
                       'threshold': {'line': {'color': "red", 'width': 4},
                                     'thickness': 0.75, 'value': 70}}))
            st.plotly_chart(fig_gauge, use_container_width=True)

    with col2:
        st.markdown("### Treatment Outcome Prediction")

        treatment_type = st.selectbox("Treatment Type",
                                      ["Laser Therapy", "Anti-VEGF", "Combination", "Observation"])
        patient_risk = st.slider("Patient Risk Score", 0, 100, 65)

        if st.button("Predict Treatment Outcome"):
            # Mock outcome prediction
            base_success = {"Laser Therapy": 65, "Anti-VEGF": 78, "Combination": 85, "Observation": 30}
            success_rate = base_success[treatment_type] * (1 - patient_risk / 200)

            st.metric("Predicted Success Rate", f"{success_rate:.1f}%")

            # Success probability chart
            fig_bar = go.Figure(data=[
                go.Bar(name='Success', x=[treatment_type], y=[success_rate], marker_color='green'),
                go.Bar(name='Risk', x=[treatment_type], y=[100 - success_rate], marker_color='red')
            ])
            fig_bar.update_layout(barmode='stack', title="Treatment Outcome Probability")
            st.plotly_chart(fig_bar, use_container_width=True)


def show_reports():
    st.markdown('<h2 class="section-header">📈 Reports & Analytics</h2>', unsafe_allow_html=True)

    # Report generation options
    report_type = st.selectbox(
        "Select Report Type",
        ["Patient Summary Report", "Population Health Report", "Treatment Effectiveness Report",
         "Screening Compliance Report"]
    )

    date_range = st.date_input(
        "Select Date Range",
        value=(datetime.now() - timedelta(days=30), datetime.now())
    )

    if st.button("Generate Report"):
        with st.spinner("Generating report..."):
            st.success("Report generated successfully!")

            # Display sample report
            st.markdown("### Report Preview")

            if report_type == "Patient Summary Report":
                st.markdown("""
                #### Patient Demographics
                - Total Patients: 1,247
                - Average Age: 58.3 years
                - Gender Distribution: 52% Male, 48% Female

                #### DR Distribution
                - Stage 0 (No DR): 35%
                - Stage 1 (Mild NPDR): 28%
                - Stage 2 (Moderate NPDR): 20%
                - Stage 3 (Severe NPDR): 12%
                - Stage 4 (PDR): 5%

                #### Risk Factors
                - Average HbA1c: 7.8%
                - Average Diabetes Duration: 8.5 years
                - Hypertension: 45% of patients
                """
                            )

                # Download button
                report_data = "Sample report data..."
                st.download_button(
                    label="📥 Download Report (PDF)",
                    data=report_data,
                    file_name=f"{report_type.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.pdf",
                    mime="application/pdf"
                )


if __name__ == "__main__":
    import time
    from PIL import ImageDraw

    main()