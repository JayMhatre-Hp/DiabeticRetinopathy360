import numpy as np
import pandas as pd
from PIL import Image
import cv2
import random
from datetime import datetime, timedelta


class EnhancedDRHelper:
    """Enhanced helper class for DR analysis"""

    def __init__(self):
        self.stages = {
            0: {
                'name': 'No DR',
                'description': 'No apparent retinopathy detected',
                'risk': 'Low',
                'follow_up': 'Annual screening',
                'color': '#27ae60',
                'key_features': ['No visible abnormalities', 'Normal retinal examination']
            },
            1: {
                'name': 'Mild NPDR',
                'description': 'Microaneurysms only',
                'risk': 'Low-Moderate',
                'follow_up': '6-12 months',
                'color': '#f39c12',
                'key_features': ['Microaneurysms present', 'No significant hemorrhages']
            },
            2: {
                'name': 'Moderate NPDR',
                'description': 'More extensive microaneurysms, hemorrhages, and exudates',
                'risk': 'Moderate',
                'follow_up': '3-6 months',
                'color': '#e67e22',
                'key_features': ['Multiple hemorrhages', 'Hard exudates', 'Cotton wool spots possible']
            },
            3: {
                'name': 'Severe NPDR',
                'description': 'Severe hemorrhages in 4 quadrants, venous beading',
                'risk': 'High',
                'follow_up': '1-3 months',
                'color': '#e74c3c',
                'key_features': ['Severe hemorrhages', 'Venous beading', 'IRMA present']
            },
            4: {
                'name': 'Proliferative DR',
                'description': 'Neovascularization, vitreous hemorrhage possible',
                'risk': 'Very High',
                'follow_up': 'Immediate referral',
                'color': '#c0392b',
                'key_features': ['Neovascularization', 'Vitreous hemorrhage', 'Fibrovascular proliferation']
            }
        }

        self.treatment_options = {
            'Mild': [
                'Optimize glycemic control',
                'Monitor blood pressure',
                'Annual follow-up'
            ],
            'Moderate': [
                'Intensive glycemic control',
                'Laser photocoagulation if indicated',
                '3-6 month follow-up'
            ],
            'Severe': [
                'Panretinal photocoagulation',
                'Anti-VEGF therapy',
                'Monthly follow-up initially'
            ],
            'Proliferative': [
                'Immediate panretinal photocoagulation',
                'Anti-VEGF injections',
                'Consider vitrectomy if hemorrhage'
            ]
        }

    def generate_comprehensive_analysis(self, image):
        """Generate comprehensive analysis of retinal image"""

        # Simulate processing time
        import time
        start_time = time.time()

        # Generate random but realistic analysis results
        severity_score = random.randint(0, 100)

        # Determine stage based on severity
        if severity_score < 10:
            stage = 0
        elif severity_score < 30:
            stage = 1
        elif severity_score < 60:
            stage = 2
        elif severity_score < 80:
            stage = 3
        else:
            stage = 4

        stage_info = self.stages[stage]

        # Generate features based on stage
        features = self._generate_features(stage)

        # Generate risk assessment
        risk_assessment = self._generate_risk_assessment(stage, severity_score)

        # Generate recommendations
        recommendations = self._generate_recommendations(stage, features)

        processing_time = time.time() - start_time

        return {
            'severity_score': severity_score,
            'stage': stage,
            'stage_info': stage_info,
            'features': features,
            'risk_assessment': risk_assessment,
            'recommendations': recommendations,
            'confidence': random.uniform(0.85, 0.98),
            'processing_time': processing_time,
            'image_quality': self._assess_image_quality(),
            'progression_risk': random.uniform(0.1, 0.9)
        }

    def _generate_features(self, stage):
        """Generate feature counts based on DR stage"""
        base_counts = {
            0: {'microaneurysms': (0, 2), 'hemorrhages': (0, 1), 'exudates': (0, 0), 'cotton_wool_spots': (0, 0)},
            1: {'microaneurysms': (3, 10), 'hemorrhages': (0, 2), 'exudates': (0, 1), 'cotton_wool_spots': (0, 0)},
            2: {'microaneurysms': (10, 25), 'hemorrhages': (5, 15), 'exudates': (3, 10), 'cotton_wool_spots': (0, 3)},
            3: {'microaneurysms': (25, 50), 'hemorrhages': (15, 35), 'exudates': (10, 25), 'cotton_wool_spots': (3, 8)},
            4: {'microaneurysms': (50, 100), 'hemorrhages': (35, 70), 'exudates': (25, 50),
                'cotton_wool_spots': (8, 20)}
        }

        counts = base_counts[stage]
        features = {}

        for feature, (min_val, max_val) in counts.items():
            count = random.randint(min_val, max_val)
            severity = self._get_severity_level(count, max_val)
            features[feature] = {
                'count': count,
                'severity': severity,
                'description': self._get_feature_description(feature, severity)
            }

        return features

    def _get_severity_level(self, count, max_val):
        """Determine severity level based on count"""
        ratio = count / max_val if max_val > 0 else 0
        if ratio < 0.3:
            return "Mild"
        elif ratio < 0.7:
            return "Moderate"
        else:
            return "Severe"

    def _get_feature_description(self, feature, severity):
        """Get description for a feature"""
        descriptions = {
            'microaneurysms': {
                'Mild': 'Few scattered microaneurysms observed',
                'Moderate': 'Multiple microaneurysms present',
                'Severe': 'Numerous microaneurysms throughout retina'
            },
            'hemorrhages': {
                'Mild': 'Few dot-blot hemorrhages',
                'Moderate': 'Multiple hemorrhages visible',
                'Severe': 'Extensive hemorrhages in multiple quadrants'
            },
            'exudates': {
                'Mild': 'Small scattered exudates',
                'Moderate': 'Moderate exudates near macula',
                'Severe': 'Extensive exudates with macular involvement'
            },
            'cotton_wool_spots': {
                'Mild': 'Isolated cotton wool spots',
                'Moderate': 'Multiple cotton wool spots',
                'Severe': 'Numerous cotton wool spots indicating severe ischemia'
            }
        }
        return descriptions.get(feature, {}).get(severity, 'Feature detected')

    def _generate_risk_assessment(self, stage, severity_score):
        """Generate risk assessment based on stage"""
        assessments = [
            {
                'type': 'Vision Loss Risk',
                'level': self._get_risk_level(severity_score),
                'description': f'Based on DR stage {stage} and severity score {severity_score}'
            },
            {
                'type': 'Progression Risk',
                'level': self._get_risk_level(severity_score + 10),
                'description': f'{self._get_progression_description(stage)}'
            },
            {
                'type': 'Macular Edema Risk',
                'level': self._get_risk_level(severity_score - 10),
                'description': f'Risk of clinically significant macular edema'
            }
        ]
        return assessments

    def _get_risk_level(self, score):
        """Convert score to risk level"""
        if score < 30:
            return "Low"
        elif score < 60:
            return "Moderate"
        elif score < 80:
            return "High"
        else:
            return "Very High"

    def _get_progression_description(self, stage):
        """Get progression description based on stage"""
        descriptions = {
            0: 'Low risk of progression with good control',
            1: 'Moderate risk, requires monitoring',
            2: 'High risk of progression to severe NPDR',
            3: 'Very high risk of progression to PDR',
            4: 'Active proliferative disease, requires immediate treatment'
        }
        return descriptions.get(stage, 'Risk assessment completed')

    def _generate_recommendations(self, stage, features):
        """Generate treatment recommendations"""
        recommendations = []

        # Stage-based recommendations
        if stage == 0:
            recommendations.append("Continue annual eye examinations")
            recommendations.append("Maintain optimal glycemic control (HbA1c < 7%)")
        elif stage == 1:
            recommendations.append("Schedule follow-up in 6-12 months")
            recommendations.append("Intensify diabetes management")
            recommendations.append("Monitor blood pressure < 130/80 mmHg")
        elif stage == 2:
            recommendations.append("Schedule follow-up in 3-6 months")
            recommendations.append("Consider laser treatment if high-risk features develop")
            recommendations.append("Refer to ophthalmologist for comprehensive evaluation")
        elif stage == 3:
            recommendations.append("Urgent ophthalmology referral within 2-4 weeks")
            recommendations.append("Consider panretinal photocoagulation")
            recommendations.append("Evaluate for anti-VEGF therapy")
        else:  # stage 4
            recommendations.append("Immediate ophthalmology referral")
            recommendations.append("Evaluate for urgent panretinal photocoagulation")
            recommendations.append("Consider anti-VEGF injections")
            recommendations.append("Monitor for vitreous hemorrhage")

        # Feature-based recommendations
        if features['microaneurysms']['severity'] == 'Severe':
            recommendations.append("Close monitoring of microaneurysm progression")

        if features['exudates']['severity'] in ['Moderate', 'Severe']:
            recommendations.append("Evaluate for clinically significant macular edema")

        return recommendations

    def _assess_image_quality(self):
        """Assess image quality"""
        qualities = ['Excellent', 'Good', 'Fair', 'Poor']
        weights = [0.3, 0.4, 0.2, 0.1]
        grade = np.random.choice(qualities, p=weights)
        score = {'Excellent': 90, 'Good': 75, 'Fair': 60, 'Poor': 40}[grade]
        return {'grade': grade, 'score': score}

    def create_enhanced_severity_gauge(self, severity_score):
        """Create a severity gauge chart"""
        import plotly.graph_objects as go

        fig = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=severity_score,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Severity Score", 'font': {'size': 24}},
            delta={'reference': 50, 'increasing': {'color': "red"}},
            gauge={
                'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
                'bar': {'color': "darkred"},
                'bgcolor': "white",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [0, 25], 'color': 'lightgreen'},
                    {'range': [25, 50], 'color': 'yellow'},
                    {'range': [50, 75], 'color': 'orange'},
                    {'range': [75, 100], 'color': 'red'}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': severity_score
                }
            }
        ))

        fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
        return fig


class RetinalImageAnalyzer:
    """Advanced retinal image analyzer"""

    def __init__(self):
        self.lesion_types = ['microaneurysm', 'hemorrhage', 'exudate', 'cotton_wool_spot']

    def preprocess_image(self, image):
        """Preprocess retinal image for analysis"""
        if isinstance(image, Image.Image):
            image = np.array(image)

        # Convert to grayscale if needed
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image

        # Apply contrast enhancement
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(gray)

        # Apply Gaussian blur for noise reduction
        blurred = cv2.GaussianBlur(enhanced, (5, 5), 0)

        return blurred

    def detect_lesions(self, image):
        """Detect lesions in retinal image"""
        preprocessed = self.preprocess_image(image)

        # Simulate lesion detection
        total_lesions = random.randint(0, 50)
        lesion_density = total_lesions / (preprocessed.shape[0] * preprocessed.shape[1]) * 1000000

        return {
            'total_lesions': total_lesions,
            'lesion_density': lesion_density,
            'affected_area_percentage': min(total_lesions * 2, 100),
            'lesion_types': {
                lesion_type: random.randint(0, total_lesions // 4)
                for lesion_type in self.lesion_types
            }
        }

    def analyze_progression_risk(self, image, analysis_results):
        """Analyze progression risk based on image features"""
        # Simulate progression risk analysis
        base_risk = analysis_results.get('severity_score', 50) / 100
        lesion_risk = random.uniform(0, 0.3)
        progression_risk = min(base_risk + lesion_risk, 0.95)

        return progression_risk


def generate_sample_patients(n=100):
    """Generate sample patient data"""
    np.random.seed(42)

    names = ['John Smith', 'Jane Doe', 'Robert Johnson', 'Maria Garcia', 'David Brown',
             'Sarah Wilson', 'Michael Lee', 'Emily Davis', 'James Taylor', 'Lisa Anderson']

    data = {
        'patient_id': [f'P{str(i).zfill(4)}' for i in range(1, n + 1)],
        'name': [random.choice(names) + ' ' + str(i) for i in range(n)],
        'age': np.random.randint(25, 85, n),
        'gender': np.random.choice(['Male', 'Female'], n),
        'diabetes_type': np.random.choice(['Type 1', 'Type 2'], n, p=[0.2, 0.8]),
        'diabetes_duration': np.random.randint(1, 30, n),
        'hba1c': np.random.uniform(5.5, 11.5, n),
        'bp_systolic': np.random.randint(110, 160, n),
        'bp_diastolic': np.random.randint(70, 100, n),
        'dr_stage': np.random.choice([0, 1, 2, 3, 4], n, p=[0.3, 0.3, 0.2, 0.1, 0.1]),
        'risk_score': np.random.uniform(0, 100, n),
        'last_screening': [datetime.now() - timedelta(days=random.randint(0, 365)) for _ in range(n)]
    }

    df = pd.DataFrame(data)

    # Add calculated fields
    df['risk_category'] = pd.cut(df['risk_score'],
                                 bins=[0, 30, 60, 80, 100],
                                 labels=['Low', 'Moderate', 'High', 'Very High'])

    return df