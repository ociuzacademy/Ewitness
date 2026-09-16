E-WITNESS - AI INCIDENT CLASSIFICATION INTEGRATION

This package integrates the supplied E-Witness incident-classification model into the existing Django app.

AI STACK
- TF-IDF Vectorizer
- Logistic Regression classifier
- Bundled event_model.pkl
- Bundled tfidf_vectorizer.pkl

SUPPORTED CATEGORIES
Accident, Assault, Fire, Medical Emergency, Other, Road Blockage, Theft

INTEGRATED WORKFLOW
1. User opens user_add_incident.html.
2. User enters the incident description and submits the incident.
3. user_add_incident() calls ewitnessapp.ai_utils.predict_incident().
4. The trained model classifies the description and calculates confidence.
5. ai_category and ai_confidence are stored in tbl_incident.
6. The user receives the classification result on the user home page after submission.
7. Police can see the AI category and confidence for pending incidents.
8. Admin can see the AI category and confidence in incident/case details.

FILES ADDED/CHANGED FOR AI
- ewitnessapp/ai_utils.py
- ewitnessapp/ai_models/event_model.pkl
- ewitnessapp/ai_models/tfidf_vectorizer.pkl
- ewitnessapp/ai_dataset/e_witness_event_dataset.csv
- ewitnessapp/migrations/0025_tbl_incident_ai_classification.py
- ewitnessapp/models.py
- ewitnessapp/views.py
- ewitnessapp/templates/user/user_add_incident.html
- ewitnessapp/templates/user/user_home.html
- ewitnessapp/templates/police/police_view_incident_details.html
- ewitnessapp/templates/admin/admin_view_incident_details.html

DATABASE FIELDS ADDED
- tbl_incident.ai_category (CharField)
- tbl_incident.ai_confidence (FloatField)

SETUP
1. Copy/merge this ewitnessapp folder into the existing E-Witness Django project.
2. Install dependencies from AI_REQUIREMENTS.txt:
   pip install -r AI_REQUIREMENTS.txt
3. Run:
   python manage.py migrate
4. Start the Django project normally.

IMPORTANT
- The bundled model was trained with scikit-learn 1.7.2; use that version to avoid model-version compatibility warnings.
- The supplied original project uses ImageField for incidentvideo; this AI integration does not change that existing field.
- The AI is an assistance/classification feature. Police verification remains part of the existing workflow.

## Python Requirement
This project requires Python 3.11.