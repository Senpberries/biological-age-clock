Biological Age Clock — NHANES 2017-2018
This project builds a biological age prediction model using real health data from the CDC's NHANES 2017-2018 survey. Biological age reflects how your body is actually aging based on blood chemistry, and can differ significantly from chronological age.
Data
Data comes from the CDC's National Health and Nutrition Examination Survey (NHANES) 2017-2018, a nationally representative study of 3,036 Americans. Biomarkers used include fasting glucose, creatinine, albumin, total cholesterol, calcium, triglycerides, and uric acid.
Model
A Random Forest Regressor was trained on 80% of the data and tested on the remaining 20%. The model achieved ~50% accuracy (R² = 0.50) on real human data. Fasting glucose was the strongest predictor of biological age, consistent with research on insulin resistance as a core aging mechanism.
Results
The model predicts biological age for each individual and calculates an age gap (biological age minus chronological age). Positive values indicate accelerated aging; negative values indicate slower aging than expected.
How to Run
Download DEMO_J.XPT, TCHOL_J.XPT, GLU_J.XPT, and BIOPRO_J.XPT from the NHANES 2017-2018 website. Update the file paths in the script to match your local directory. Run nhanes_clock.py with Python 3.11.
