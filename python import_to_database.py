import pandas as pd
import pymysql
from sqlalchemy import create_engine

# 1. የሲኤስቪ (CSV) ፋይሉን ማንበብ
csv_file = "adama_students_dataset.csv"
print(f"የተማሪዎች መረጃ ከ {csv_file} ላይ እያነበብኩ ነው...")
df = pd.read_csv(csv_file)

# 2. ከMySQL ዳታቤዝ ጋር መገናኘት 
# (ዳታቤዝህ 'eduguard' መሆኑን እና ፓስወርድ ከሌለው ባዶ መሆኑን አረጋግጥ)
engine = create_engine("mysql+pymysql://root:@localhost/eduguard")

# 3. መረጃውን ወደ 'students' ቴብል ማስገባት
print("መረጃውን ወደ ዳታቤዝ እያስገባሁ ነው (ይህ ጥቂት ሰከንዶች ሊወስድ ይችላል)...")
df.to_sql("students", con=engine, if_exists="append", index=False)

print("🎉 እንኳን ደስ አለህ! 20,000 የተማሪዎች መረጃ በተሳካ ሁኔታ ወደ ዳታቤዝህ ገብቷል!")