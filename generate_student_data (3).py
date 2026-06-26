"""
========================================================
  Synthetic Student Data Generator (Stream-Based)
  Adama City Secondary Schools - Ethiopia
  Project: Early Detection of At-Risk Students
  University: Rift Valley University (Private)
  Developer: Gadisa Bekele | 2025/2026
========================================================

SUBJECT STRUCTURE (matches Ethiopian Grade 11-12 streams):
  Common subjects (all students):
    - Mathematics, English

  Natural Science stream (የተፈጥሮ ሳይንስ):
    - Physics, Chemistry, Biology

  Social Science stream (የማህበራዊ ሳይንስ):
    - Economics, History, Geography

HOW TO RUN:
    pip install pandas numpy
    python generate_student_data.py

OUTPUT:
    adama_students_dataset.csv
========================================================
"""

import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

# ---- Configuration ----
NUM_STUDENTS = 20000

SCHOOLS = [
    "Adama Secondary School",
    "Adama Preparatory School",
    "Berta Secondary School",
    "Hora Secondary School",
    "Koka Secondary School"
]

GRADES = ["Grade 9", "Grade 10", "Grade 11", "Grade 12"]
GENDER = ["Male", "Female"]
REGIONS = ["Adama City", "Surrounding Woreda", "Other"]
STREAMS = ["Natural Science", "Social Science"]

# ---- Helper Functions ----

def generate_student_id(i):
    return f"ADM-{2025}-{str(i).zfill(5)}"

def generate_grade_score(is_at_risk, subject_difficulty=1.0):
    """Generate a subject score (0-100) based on risk status."""
    if is_at_risk:
        mean = random.uniform(35, 55)
        std = 10
    else:
        mean = random.uniform(60, 85)
        std = 12
    score = np.random.normal(mean * subject_difficulty, std)
    return round(max(0, min(100, score)), 1)

def generate_attendance(is_at_risk):
    if is_at_risk:
        return round(random.uniform(40, 74), 1)
    else:
        return round(random.uniform(75, 100), 1)

def generate_study_hours(is_at_risk):
    if is_at_risk:
        return round(random.uniform(0.5, 2.0), 1)
    else:
        return round(random.uniform(2.0, 6.0), 1)

def generate_parent_education():
    levels = ["No Education", "Primary", "Secondary", "Higher Education"]
    weights = [0.15, 0.35, 0.30, 0.20]
    return random.choices(levels, weights=weights)[0]

def generate_family_income():
    categories = ["Below 2000", "2000-5000", "5000-10000", "Above 10000"]
    weights = [0.25, 0.40, 0.25, 0.10]
    return random.choices(categories, weights=weights)[0]

def generate_distance_to_school():
    return round(random.uniform(0.5, 20.0), 1)

def generate_disciplinary_actions(is_at_risk):
    return random.randint(1, 5) if is_at_risk else random.randint(0, 1)

def generate_extracurricular(is_at_risk):
    if is_at_risk:
        return random.choices(["Yes", "No"], weights=[0.2, 0.8])[0]
    return random.choices(["Yes", "No"], weights=[0.6, 0.4])[0]

def generate_internet_access():
    return random.choices(["Yes", "No"], weights=[0.35, 0.65])[0]

def generate_previous_failures(is_at_risk):
    return random.randint(1, 4) if is_at_risk else random.randint(0, 1)

def generate_teacher_support(is_at_risk):
    return random.randint(1, 3) if is_at_risk else random.randint(3, 5)

# ---- Main Data Generation ----

print("=" * 55)
print("  Generating Synthetic Student Dataset (Stream-Based)")
print("  Adama City Secondary Schools, Ethiopia")
print("  Gadisa Bekele | RVU 2025/2026")
print("=" * 55)

data = []

for i in range(1, NUM_STUDENTS + 1):

    is_at_risk = random.choices([1, 0], weights=[0.30, 0.70])[0]

    student_id = generate_student_id(i)
    school = random.choice(SCHOOLS)
    grade = random.choice(GRADES)
    gender = random.choice(GENDER)
    age = {"Grade 9": random.randint(14, 17),
           "Grade 10": random.randint(15, 18),
           "Grade 11": random.randint(16, 19),
           "Grade 12": random.randint(17, 20)}[grade]
    region = random.choices(REGIONS, weights=[0.60, 0.30, 0.10])[0]

    # ── Stream assignment ──
    # Grade 9 & 10 students are not yet streamed in the Ethiopian system
    # (General Secondary Education); streaming starts at Grade 11-12
    # (Preparatory). For consistency in this prototype, we assign a
    # stream to every student so the dataset has uniform structure.
    stream = random.choice(STREAMS)

    # ── Common subjects (all students) ──
    math_score    = generate_grade_score(is_at_risk, 1.0)
    english_score = generate_grade_score(is_at_risk, 1.05)

    # ── Stream-specific subjects ──
    if stream == "Natural Science":
        physics_score   = generate_grade_score(is_at_risk, 1.0)
        chemistry_score = generate_grade_score(is_at_risk, 1.02)
        biology_score   = generate_grade_score(is_at_risk, 0.98)
        economics_score = None
        history_score   = None
        geography_score  = None
        stream_scores = [physics_score, chemistry_score, biology_score]
    else:  # Social Science
        physics_score   = None
        chemistry_score = None
        biology_score   = None
        economics_score = generate_grade_score(is_at_risk, 1.0)
        history_score   = generate_grade_score(is_at_risk, 0.97)
        geography_score = generate_grade_score(is_at_risk, 0.99)
        stream_scores = [economics_score, history_score, geography_score]

    average_score = round((math_score + english_score + sum(stream_scores)) / 5, 1)

    # ── Behavioral & Social Features ──
    attendance_pct        = generate_attendance(is_at_risk)
    study_hours_per_day   = generate_study_hours(is_at_risk)
    disciplinary_actions  = generate_disciplinary_actions(is_at_risk)
    extracurricular       = generate_extracurricular(is_at_risk)
    previous_failures     = generate_previous_failures(is_at_risk)
    teacher_support        = generate_teacher_support(is_at_risk)

    # ── Socioeconomic Features ──
    parent_education  = generate_parent_education()
    family_income     = generate_family_income()
    internet_access   = generate_internet_access()
    distance_km        = generate_distance_to_school()

    at_risk = is_at_risk

    data.append({
        "student_id":           student_id,
        "school":               school,
        "grade":                grade,
        "stream":               stream,
        "gender":               gender,
        "age":                  age,
        "region":               region,
        "math_score":           math_score,
        "english_score":        english_score,
        "physics_score":        physics_score,
        "chemistry_score":      chemistry_score,
        "biology_score":        biology_score,
        "economics_score":      economics_score,
        "history_score":        history_score,
        "geography_score":      geography_score,
        "average_score":        average_score,
        "attendance_pct":       attendance_pct,
        "study_hours_per_day":  study_hours_per_day,
        "disciplinary_actions": disciplinary_actions,
        "extracurricular":      extracurricular,
        "previous_failures":    previous_failures,
        "teacher_support":      teacher_support,
        "parent_education":     parent_education,
        "family_income":        family_income,
        "internet_access":      internet_access,
        "distance_km":          distance_km,
        "at_risk":              at_risk
    })

df = pd.DataFrame(data)

output_file = "adama_students_dataset.csv"
df.to_csv(output_file, index=False)

print(f"\n✅ Dataset created successfully!")
print(f"\n📊 Dataset Summary:")
print(f"   Total Students  : {len(df)}")
print(f"   At-Risk Students: {df['at_risk'].sum()} ({df['at_risk'].mean()*100:.1f}%)")
print(f"   Safe Students   : {(df['at_risk']==0).sum()} ({(df['at_risk']==0).mean()*100:.1f}%)")
print(f"\n🎓 Stream Distribution:")
print(df['stream'].value_counts().to_string())
print(f"\n📚 Schools Distribution:")
print(df['school'].value_counts().to_string())
print(f"\n📈 Average Scores by Risk Status:")
print(df.groupby('at_risk')['average_score'].mean().rename({0:'Not At-Risk', 1:'At-Risk'}))
print(f"\n💾 Saved to: {output_file}")
print(f"\n{'='*55}")
print("  Next Step: Run students_table.sql, then import_to_database.py")
print(f"{'='*55}")
