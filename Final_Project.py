import os 
import pandas as pd

os.getcwd() #checked current working directory
fps = pd.read_csv ("/Users/lizashurubor/Desktop/Coding_Economists/fatal-police-shootings-data.csv") #Saved under the variable to store it and have access easier

fps.describe() #decribes mean,min,max ... of the columns
print(fps.columns) #prints columns names
print(fps.head()) #shows first 5 rows to see the structure of the data
print(fps.info()) #shows info about the columns like types and number of values

dir(pd) #i needed to check pandas documentations
help(pd.to_datetime) #specific function check

print(fps['date'].dtype) #checking initial type of the ddata stored in 'date' column
fps['date'] = pd.to_datetime(fps['date'], errors='coerce') #reading date as a date instead of string with invalid/missing info returning as "NaT"(Not a Time) 
fps.groupby(fps['date'].dt.year).size() #checking how many shootings occured each yeaar
fps.groupby(fps['date'].dt.year).size().plot(kind='bar', title='Fatal Police Shootings per Year') #creating a grapgh to see rising/falling trends of number of fatal shootings per year; 
#from 2015 till 2019 quite liniar, gradually increasing from 2019 upto 2024 by 200

fps_cleaned = fps.copy() # furhter changes of dataset stored only on this copy 

print(fps['age'].dtype) #checking type of data in age column
fps_cleaned["age"] = pd.to_numeric(fps_cleaned["age"], errors="coerce") #turning data containing age in numeric data instead string
fps_cleaned["date"] = pd.to_datetime(fps_cleaned["date"], errors="coerce") #reading date as a date instead of string with invalid/missing info returning as "NaT"(Not a Time) 
fps_cleaned["gender"] = fps_cleaned["gender"].str.lower().str.strip() #making everything lower case and removing extra spaces if there are any to prevent mistakes when filtering
fps_cleaned["gender"] = fps_cleaned["gender"].replace({"male": "M", "female": "F"}) #replacing in data male for M and female for F
fps_cleaned = fps_cleaned[fps_cleaned["gender"].isin(["M", "F"])] #removing data in gender column differing from M and F
fps_cleaned = fps_cleaned.dropna(subset=["age"]) # droping rows with missing age
fps_cleaned = fps_cleaned.dropna(subset=["race"]) # drop rows with missing race
fps_cleaned["age"] = fps_cleaned["age"].astype(int) # turning age type from float to int
fps_cleaned["year"] = fps_cleaned["date"].dt.year # creating new 'year' variable that stores only year extracted from data column

table_race_year = (fps_cleaned.groupby(["race", "year"]).size().reset_index(name="number_shootings")) #groups cleaned data by race and year, counts number of rows (shootings) in these groups;
#the result is turned into a table with the column called 'number_shootings' which stores the count

main_path = "/Users/lizashurubor/Desktop/Coding_Economists" #main folder pathway
table_folder = os.path.join(main_path, "outputs", "tables") #combining folder names in the file pathway for easier use 
os.makedirs(table_folder, exist_ok=True) #creating the folder if it does not exist already 
file_path = os.path.join(table_folder, "table_race_year.csv") #file path to save the table as csv
table_race_year.to_csv(file_path, index=False) #table saving to the outputs -> tables folder

race_list = sorted(fps_cleaned["race"].unique().tolist()) #sorted by alphabethic order all unique races 
avg_age_by_race = {} #creating empty dictionary 

for race in race_list: #initiating a for loop thrugh each race in the list above
    race_data = fps_cleaned[fps_cleaned["race"] == race] #selecting only rows corresponding to the current race that for loop picked up
    avg_age = race_data["age"].mean() #calculating average age for the picked racr
    avg_age_by_race[race] = avg_age #storing the result in the dictionary 

print("Average age by race:", avg_age_by_race) #showing the output of the dictionary

cleaned_folder = os.path.join(main_path, "data", "cleaned") #path to the cleaned ddata fplder 
os.makedirs(cleaned_folder, exist_ok=True) #creating folder if doesn't exist already
cleaned_path = os.path.join(cleaned_folder, "fatal_police_shootings_clean_python.csv") #pathway to where to stor cleaned data
fps_cleaned.to_csv(cleaned_path, index=False) #saving the cleaned data in the specific folder as csv file
