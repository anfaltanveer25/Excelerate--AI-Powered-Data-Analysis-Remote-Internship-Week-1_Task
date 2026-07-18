import pandas as pd
import matplotlib.pyplot as plt
#     load dataset
df=pd.read_csv('RIT+Opportunity+Wise+Data+-+Sheet1.csv')

#     understand the dataset
print(df.head())
print(df.tail())

#     shape of dataset
print("Rows and Columns:")
print(df.shape)

#     columns names 
print('Columns Names:   ')   
print(df.columns)

#     dataset information 
print(df.info())

#     datatype 
print('Datatypes: ')
print(df.dtypes)

# Check missing values 
print('Missing Values in Dataset: ')
print(df.isnull().sum())

# Fill categorical missing values
categorical_cols = [
    "Gender",
    "Country",
    "Institution Name",
    "Current/Intended Major",
    "Status Description"
]

for col in categorical_cols:
    df[col] = df[col].fillna("Unknown")

# Convert date columns safely
date_cols = [
    "Learner SignUp DateTime",
    "Opportunity End Date",
    "Entry created at",
    "Apply Date",
    "Opportunity Start Date",
    "Date of Birth"
]

for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors="coerce")

#Duplicate Rows
print("Duplicate Rows =",df.duplicated().sum())

#  Remove Duplucated 
df = df.drop_duplicates()

#Formating inconsistances
text_cols = [
    "Institution Name",
    "Current/Intended Major",
    "Opportunity Category",
    "Status Description"
]

for col in text_cols:
    df[col] = df[col].str.strip().str.title()
    
# Shape After Removing Duplicate rows
print(df.shape)

#Statistical summary 
print(df.describe())
print(df.describe(include='object'))

# Categorical Data Analysis
columns = [
    "Opportunity Category",
    "Status Description",
    "Gender",
    "Country"
]

for col in columns:
    print(f"{col} Value Counts")
    print(df[col].value_counts())


#==================================
#      visilization
#==================================

#Opportunity Category Distribution
plt.figure(figsize=(10,5))

df["Opportunity Category"].value_counts().plot(kind="bar")

plt.title("Opportunity Category Distribution")
plt.xlabel("Opportunity Category")
plt.ylabel("Count")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("Opportunity_Category_Distribution.png", dpi=300, bbox_inches="tight")

# Gender Distribution 
plt.figure(figsize=(6,6))

df["Gender"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Gender Distribution")
plt.ylabel("")
plt.savefig("Gender Distribution.png", dpi=300, bbox_inches="tight")

#Countries Top 10
plt.figure(figsize=(12,6))

df["Country"].value_counts().head(10).plot(
    kind="bar"
)

plt.title("Top 10 Countries")
plt.xlabel("Country")
plt.ylabel("Number of Students")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Top 10 Countries.png", dpi=300, bbox_inches="tight")

#Status Description Distribution
plt.figure(figsize=(10,6))

df["Status Description"].value_counts().plot(
    kind="bar"
)

plt.title("Application Status")
plt.xlabel("Status")
plt.ylabel("Count")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Status Description Distribution.png", dpi=300, bbox_inches="tight")

#Opportunity Category vs Gender
category_gender = pd.crosstab(
    df["Opportunity Category"],
    df["Gender"]
)

category_gender.plot(
    kind="bar",
    figsize=(12,6)
)

plt.title("Opportunity Category by Gender")
plt.xlabel("Opportunity Category")
plt.ylabel("Number of Students")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Opportunity Category vs Gender.png" ,dpi=300, bbox_inches="tight")

#Opportunity Category vs Status
category_status = pd.crosstab(
    df["Opportunity Category"],
    df["Status Description"]
)

category_status.plot(
    kind="bar",
    figsize=(14,6)
)

plt.title("Opportunity Category vs Status")
plt.xlabel("Opportunity Category")
plt.ylabel("Count")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("Opportunity Category vs Status.png" ,dpi=300, bbox_inches="tight")

#Institution Wise Top 10 Students
plt.figure(figsize=(12,6))

df["Institution Name"].value_counts().head(10).plot(
    kind="bar"
)

plt.title("Top 10 Institutions")
plt.xlabel("Institution")
plt.ylabel("Students")

plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("Institution Wise Top 10 Students.png" ,dpi=300, bbox_inches="tight")


#Age Distribution
df["Date of Birth"] = pd.to_datetime(df["Date of Birth"])

df["Age"] = (
    pd.Timestamp.today() - df["Date of Birth"]
).dt.days // 365

plt.figure(figsize=(10,6))

plt.hist(
    df["Age"].dropna(),
    bins=20
)

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Students")

plt.tight_layout()
plt.savefig("Age Distribution.png" ,dpi=300, bbox_inches="tight")

#Top Majors
plt.figure(figsize=(12,6))

df["Current/Intended Major"].value_counts().head(10).plot(
    kind="bar"
)

plt.title("Top 10 Majors")
plt.xlabel("Major")
plt.ylabel("Students")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Top Majors.png", dpi=300, bbox_inches="tight")

#Save Cleaned dataset
df.to_csv("Week1_Cleaned_Student_Participation_Dataset.csv", index=False)
print("Cleaned dataset is saved succesfully")