import streamlit as st
import pandas as pd
import pickle
import sklearn

st.set_page_config(
    page_title="Employee Performance Prediction",
    layout="wide",
    initial_sidebar_state="expanded"
)

def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css("style.css")

st.sidebar.header("About This Project")
st.sidebar.markdown("""
A Machine Learning solution that predicts an employee’s **performance rating**  
using demographic, experience, and behavioral data.
""")

st.sidebar.subheader("Technical Details")
st.sidebar.markdown("""
- **Algorithm:** Random Forest Classifier  
- **Preprocessing:** Manual Encoding for categorical features, StandardScaler for numeric features 
- **Dataset:** 1,200 employee records, 28 features  
- **Accuracy:** 97.14%
""")

st.sidebar.subheader("Impact")
st.sidebar.markdown("""
Helps organizations perform **data-driven performance evaluations**  
and optimize **training, promotion, and retention strategies**.
""")

st.sidebar.markdown("---")
st.sidebar.write("Made by **Karthikeyan**")

st.title("Employee Performance Prediction")
st.markdown("""
<div style="text-align: center; font-size: 1.2rem; color: #e5e7eb;">
Please enter the following details to predict the employee’s performance rating.
</div>
""", unsafe_allow_html=True)


def load_pickle(file_path):
    try:
        with open(file_path, "rb") as f:
            obj = pickle.load(f)
        return obj, None
    except AttributeError as e:
        if "_RemainderColsList" in str(e):
            return None, (
                f"Cannot load {file_path} due to scikit-learn version mismatch.\n"
                f"Your current scikit-learn version: {sklearn.__version__}\n"
                "Please recreate the pickle in this environment or downgrade scikit-learn."
            )
        else:
            return None, str(e)
    except Exception as e:
        return None, str(e)


preprocessor, preproc_err = load_pickle("preprocessor.pkl")
model, model_err = load_pickle("model.pkl")

if preproc_err:
    st.error(preproc_err)
if model_err:
    st.error(model_err)

with st.container():
    st.subheader("General Information")
    col1, col2 = st.columns(2)
    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"])
        marital_status = st.selectbox("Marital Status", ["Single", "Married", "Divorced"])
    with col2:
        age = st.number_input("Age (in years)", min_value=18, max_value=60, value=30)
        distance_from_home = st.number_input("Distance From Home (in km)", min_value=0, max_value=30, value=5)

with st.container():
    st.subheader("Work Information")
    col3, col4 = st.columns(2)
    with col3:
        emp_job_role = st.selectbox("Job Role", [
            "Manager", "Researcher", "Developer",
            "Sales Executive", "Analyst", "HR", "Other"
        ])
        department = st.selectbox("Department", [
            "Data Science", "Development", "Finance",
            "Human Resources", "Research & Development", "Sales"
        ])
    with col4:
        business_travel = st.selectbox("Business Travel Frequency", ["Non-Travel", "Travel_Rarely", "Travel_Frequently"])
        overtime = st.selectbox("Overtime", ["No", "Yes"])

with st.container():
    st.subheader("Training & Education")
    col5, col6 = st.columns(2)
    with col5:
        education = st.selectbox("Educational Background", [
            "Human Resources", "Life Sciences", "Marketing",
            "Medical", "Other", "Technical Degree"
        ])

        education_choice = st.selectbox(
            "Education Level",
            ["Below College", "College", "Bachelor", "Master", "Doctor"]
        )
        education_map = {
            "Below College": 1,
            "College": 2,
            "Bachelor": 3,
            "Master": 4,
            "Doctor": 5
        }
        emp_education_level = education_map[education_choice]

    with col6:
        training_times_last_year = st.number_input("Trainings Attended Last Year (0–10)", min_value=0, max_value=10, value=2)

with st.container():
    st.subheader("Experience & Performance Factors")
    col7, col8 = st.columns(2)
    with col7:
        env_sat_choice = st.selectbox("Environment Satisfaction", ["Low", "Medium", "High", "Very High"])
        env_sat_map = {"Low": 1, "Medium": 2, "High": 3, "Very High": 4}
        emp_environment_satisfaction = env_sat_map[env_sat_choice]

        emp_hourly_rate = 65

        job_inv_choice = st.selectbox("Job Involvement", ["Low", "Medium", "High", "Very High"])
        job_inv_map = {"Low": 1, "Medium": 2, "High": 3, "Very High": 4}
        emp_job_involvement = job_inv_map[job_inv_choice]

        job_level_choice = st.selectbox("Job Level", ["Entry Level", "Junior", "Mid Level", "Senior", "Executive"])
        job_level_map = { "Entry Level": 1, "Junior": 2, "Mid Level": 3, "Senior": 4,"Executive": 5}
        emp_job_level = job_level_map[job_level_choice]

        job_sat_choice = st.selectbox("Job Satisfaction", ["Low", "Medium", "High", "Very High"])
        job_sat_map = {"Low": 1, "Medium": 2, "High": 3, "Very High": 4}
        emp_job_satisfaction = job_sat_map[job_sat_choice]

        num_companies_worked = st.number_input("Number of Companies Worked (0–10)", min_value=0, max_value=10, value=2)
        emp_last_salary_hike_percent = st.number_input("Last Salary Hike Percentage (%)", min_value=10, max_value=25, value=15)
        attrition = st.selectbox("Attrition (Has the employee left the company?)", ["No", "Yes"])
    with col8:
        rel_sat_choice = st.selectbox("Satisfaction with Workplace Relationships", ["Low", "Medium", "High", "Very High"])
        rel_sat_map = {"Low": 1, "Medium": 2, "High": 3, "Very High": 4}
        emp_relationship_satisfaction = rel_sat_map[rel_sat_choice]

        total_work_experience_in_years = st.number_input("Total Work Experience (in Years)", min_value=0, max_value=40, value=10)

        work_life_choice = st.selectbox("Work-Life Balance", ["Bad", "Good", "Better", "Best"])
        work_life_map = {"Bad": 1, "Good": 2, "Better": 3, "Best": 4}
        emp_work_life_balance = work_life_map[work_life_choice]

        experience_years_at_this_company = st.number_input("Experience at Current Company (in Years)", min_value=0, max_value=40, value=5)
        experience_years_in_current_role = st.number_input("Experience in Current Role (in Years)", min_value=0, max_value=18, value=3)
        years_since_last_promotion = st.number_input("Years Since Last Promotion", min_value=0, max_value=15, value=1)
        years_with_curr_manager = st.number_input("Years with Current Manager", min_value=0, max_value=17, value=3)

predict_btn = st.button("Predict Performance")

if predict_btn:
    if preprocessor is None or model is None:
        st.warning("Cannot make predictions because the model or preprocessor is not loaded.")
    else:
        input_df = pd.DataFrame([{
            'Age': age,
            'DistanceFromHome': distance_from_home,
            'EmpEducationLevel': emp_education_level,
            'EmpEnvironmentSatisfaction': emp_environment_satisfaction,
            'EmpHourlyRate': emp_hourly_rate,
            'EmpJobInvolvement': emp_job_involvement,
            'EmpJobLevel': emp_job_level,
            'EmpJobSatisfaction': emp_job_satisfaction,
            'NumCompaniesWorked': num_companies_worked,
            'EmpLastSalaryHikePercent': emp_last_salary_hike_percent,
            'EmpRelationshipSatisfaction': emp_relationship_satisfaction,
            'TotalWorkExperienceInYears': total_work_experience_in_years,
            'TrainingTimesLastYear': training_times_last_year,
            'EmpWorkLifeBalance': emp_work_life_balance,
            'ExperienceYearsAtThisCompany': experience_years_at_this_company,
            'ExperienceYearsInCurrentRole': experience_years_in_current_role,
            'YearsSinceLastPromotion': years_since_last_promotion,
            'YearsWithCurrManager': years_with_curr_manager,
            'Gender': gender,
            'EducationBackground': education,
            'MaritalStatus': marital_status,
            'EmpDepartment': department,
            'EmpJobRole': emp_job_role,
            'BusinessTravelFrequency': business_travel,
            'OverTime': overtime,
            'Attrition': attrition
        }])

        input_df['Gender'] = input_df['Gender'].map({'Male': 1, 'Female': 0})
        input_df['EducationBackground'] = input_df['EducationBackground'].map({
            'Life Sciences': 5, 'Medical': 4, 'Marketing': 3, 'Technical Degree': 2, 'Other': 1, 'Human Resources': 0
        })
        input_df['MaritalStatus'] = input_df['MaritalStatus'].map({'Married': 2, 'Single': 1, 'Divorced': 0})
        input_df['EmpDepartment'] = input_df['EmpDepartment'].map({
            'Sales': 5, 'Development': 4, 'Research & Development': 3, 'Human Resources': 2, 'Finance': 1, 'Data Science': 0
        })
        input_df['EmpJobRole'] = input_df['EmpJobRole'].map({
            "Sales Executive": 18, "Developer": 17, "Manager R&D": 16, "Research Scientist": 15,
            "Sales Representative": 14, "Laboratory Technician": 13, "Senior Developer": 12, "Manager": 11,
            "Finance Manager": 10, "Human Resources": 9, "Technical Lead": 8, "Manufacturing Director": 7,
            "Healthcare Representative": 6, "Data Scientist": 5, "Research Director": 4, "Business Analyst": 3,
            "Senior Manager R&D": 2, "Delivery Manager": 1, "Technical Architect": 0
        })
        input_df['BusinessTravelFrequency'] = input_df['BusinessTravelFrequency'].map({
            'Travel_Rarely': 2, 'Travel_Frequently': 1, 'Non-Travel': 0
        })
        input_df['OverTime'] = input_df['OverTime'].map({'No': 1, 'Yes': 0})
        input_df['Attrition'] = input_df['Attrition'].map({'No': 1, 'Yes': 0})

        try:
            X_processed = preprocessor.transform(input_df)
            pred = model.predict(X_processed)[0]

            if pred == 1:
                label = "Very Low Performance"
                css_class = "prediction-verylow"
            elif pred == 2:
                label = "Low Performance"
                css_class = "prediction-low"
            elif pred == 3:
                label = "Good Performance"
                css_class = "prediction-good"
            elif pred == 4:
                label = "Outstanding Performance"
                css_class = "prediction-outstanding"
            else:
                label = f"Performance: {pred}"
                css_class = "prediction-good"

            st.markdown(f'<div class="prediction-card {css_class}"> {label}</div>', unsafe_allow_html=True)

        except Exception as e:
            st.error(f"Error during prediction: {e}")
