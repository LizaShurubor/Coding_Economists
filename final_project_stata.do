clear all

import delimited "C:\Users\Shurubor_Yelizavieta\Desktop\Coding_Economists\fatal-police-shootings-data.csv", varnames(1) encoding(UTF-8) clear  //importing data 

cd "C:\Users\Shurubor_Yelizavieta\Desktop\Coding_Economists" //setting working directory
pwd //checking working directory

browse //getting to know data
describe //getting to know data
list in 1/10 //getting to know data

capture mkdir "outputs" //creating folders for future storage
capture mkdir "outputs/tables" //creating folders for future storage
capture mkdir "clean_data" //creating folders for future storage

gen date_stata = date(date, "YMD") //converting the data under "date" to STata date var
format date_stata %td //displaying the new date var in the standart date format 
drop date //dropping old var under name date
rename date_stat date //renaming the new var to "date"
list date in 1/10 //checking first 10 just to make sure all worked fine

gen year = year(date) //extracting only year from the "date" var
bysort race: egen avg_age_race = mean(age) //calc mean age and saving output to new var
list race age avg_age_race //displaying the result

tabulate gender //frequency table
tabulate race //frequency table
tabulate race gender //frequency race given gender 

drop if missing(age) //dropping where age not given 
drop if race == "" //dropping where race is an empty str 
replace gender = "M" if gender == "male" //replacing the observation in gender from male to M
replace gender = "F" if gender == "female" //replacing the observation in gender from female to F
replace age = 1 if age < 25 //creating groups of age to replace observaitons
replace age = 2 if inrange(age,25,39) //creating groups of age to replace observaitons
replace age = 3 if inrange(age,40,59) //creating groups of age to replace observaitons
replace age = 4 if age >= 60 //creating groups of age to replace observaitons
label define age 1 "<25" 2 "25–39" 3 "40–59" 4 "60+" //defining labels for the groups
label values age age_group  //attaching these labels to variables of age_group

save "clean_data/fatal_police_shootings_clean.dta", replace //saving the altered data set in stata format
export delimited using "clean_data/fatal_police_shootings_clean.csv", replace //saving it in csv as well 

preserve //saving full dataset in the memory (to avoid any errors with data operations)
bysort race: keep if _n == 1 //keeping only one observ per race for the table
keep race avg_age_race //keeping only race and average age
export delimited using "outputs/tables/mean_age_by_race.csv", replace //exporting in the format csv the table
restore //restoring the original dataset (again to avoid any problems)

preserve //preserving before collapsing
contract year, freq(shootings) //collapsing to number of shootings per year
sort year //sorting years in order

//making the line graph of shootings over years: adding graph title, labeling axes, making line thicker and blue
twoway line shootings year, ///
    title("Fatal police shootings per year") ///
    xtitle("Year") ytitle("Number of shootings") ///
    lwidth(medthick) lcolor(blue) 

graph export "outputs/shootings_by_year.png", replace //saving graph in the folder as png
restore //restoring original data set (i do this to avoid errors throughout my code)

save "clean_data/fatal_police_shootings_clean.dta", replace //saving final cleaned data just in case :)
export delimited using "clean_data/fatal_police_shootings_clean.csv", replace //saving in csv as well again :)
