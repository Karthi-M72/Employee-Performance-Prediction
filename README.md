# 👥 Employee Performance Prediction – Machine Learning Project

**Dataset Credit:** Employee Performance Dataset
**Dataset Size:** ~1,200 rows × 28 columns (mix of categorical & numerical features)


## 🎯 Objective

The aim of this project is to build a **Machine Learning model** that predicts an employee’s **performance rating**.

This helps organizations to:

* Identify high-performing employees for rewards and promotions.
* Detect employees who may need additional training or support.
* Optimize HR strategies for talent retention and workforce planning.
* Enable data-driven decision-making for performance improvement initiatives.


## 🔑 Key Insights from the Analysis

* The **Development department** demonstrates the highest overall performance rating among all departments.
* **Sales employees** mostly have a performance rating of level 3, with males slightly outperforming females.
* **HR employees** show strong performance among females, though older employees tend to perform lower.
* **Data Science** has the highest proportion of level 3 performers and the fewest level 2 performers, showing consistent top performance.
* Performance trends vary by **age, experience, and department**, highlighting the need for feature-aware modeling.

**Top 3 Key Factors Influencing Employee Performance (Random Forest):**

* **Last Salary Hike (24.02%)** – Major driver of motivation and performance.
* **Environment Satisfaction (21.38%)** – Positive work culture boosts productivity.
* **Years Since Last Promotion (19.43%)** – Timely promotions enhance engagement.

Other models (Gradient Boosting, Decision Tree) showed smaller contributions from features like Age, Distance from Home, and Education Level.

**Encoding Techniques Used:**

* **Manual Encoding:** Assigns numerical values to categorical labels based on a predefined mapping.
* **Frequency Encoding:** Converts categorical variables into numbers by replacing each category with its frequency in the dataset.


## ✅ Recommended Actions

* **Enhance Employee Environment Satisfaction** – Focus on improving workplace culture and employee well-being.
* **Salary Hikes as Motivation** – Provide regular increments to maintain morale and encourage high performance.
* **Frequent Promotions** – Consider structured promotions to boost engagement.
* **Improve Work-Life Balance** – Policies supporting better balance can increase productivity.
* **HR Recruitment Strategy** – Emphasize diversity, especially where female employees perform strongly.
* **Focus on High-Performing Departments** – Replicate best practices from Development and Sales across other departments.
* **Recognize High-Performing Yet Dissatisfied Employees** – Address concerns of employees with low satisfaction while leveraging their strong performance.


## 🛠️ What I Worked On

* Started with a structured employee dataset (~**1,200 rows × 28 columns**).

* Performed **data preprocessing**:

  * Encoded categorical variables using **Manual & Frequency Encoding**
  * Scaled numerical features with **StandardScaler**
  * Handled class imbalance using **SMOTE**
  * Train-test split for robust evaluation

* Conducted **Exploratory Data Analysis (EDA)** to identify key factors influencing employee performance.

* Built and compared multiple ML models:

  * Decision Tree
  * Random Forest
  * Gradient Boosting
  * Decision Tree with Hyperparameter Tuning
  * Random Forest with Hyperparameter Tuning
  * Gradient Boosting with Hyperparameter Tuning

* Evaluated models using **Accuracy, Precision, Recall, and F1-score**.


## 📊 Model Performance

**Best Performing Model:** **Random Forest Classifier**

* **Accuracy (Test Set):** 97.14%

**Other models for comparison:**

* Random Forest (Hyperparameter Tuning): 96.95%
* Decision Tree: 93.71%
* Decision Tree (Hyperparameter Tuning): 89.14%
* Gradient Boosting: 97.14%
* Gradient Boosting (Hyperparameter Tuning): 96.76%

**Random Forest provided the most reliable performance for predicting employee performance.**

**Why Not Gradient Boosting:**
Although Gradient Boosting achieves comparable accuracy, it is more sensitive to hyperparameters, which can reduce stability on new data and increase training/prediction time.


## 🌟 Impact

* Strengthened skills in **data preprocessing, feature engineering, and ML model building**.
* Demonstrated how **machine learning can optimize HR strategies** by identifying high performers and employees needing support.
* Showcased the importance of **data-driven insights** for performance management, talent retention, and organizational planning.
