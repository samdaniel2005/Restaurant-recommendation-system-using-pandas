#Library for data handling
import pandas as pd

#Data cleaning
#process 1 Load csv file
df = pd.read_csv("Dataset .csv")

#process 2 keep only useful columns
df =df[['Restaurant Name',
        'Cuisines',
        'Price range',
        'Aggregate rating',
        'Votes'
        ]]

#process 4 Remove the Restaurant without removing cuisines info
df=df.dropna(subset=['Cuisines'])

#process 5 convert the text into lower case for easy matching
df['Cuisines']=df['Cuisines'].str.lower()

#simple recommendation logic
def recommend_by_cuisine(cuisine):
#convert user input to lowercase
    cuisine=cuisine.lower()
    #keep restaurant that matches cuisine
    filtered=df[df['Cuisines'].str.contains(cuisine)]

    #best rated & popular first
    filtered=filtered.sort_values(by=['Aggregate rating','Votes'],ascending = False)
    #show top 5
    return filtered.head(5)

def recommend_restaurant(cuisine, price_range, min_rating):
    filtered = df[
        (df['Cuisines'].str.contains(cuisine.lower())) &
        (df['Price range'] == price_range) &
        (df['Aggregate rating'] >= min_rating)
    ]

    filtered = filtered.sort_values(by=['Aggregate rating', 'Votes'],ascending=False)

    return filtered.head(5)

result = recommend_restaurant(
    cuisine = "italian",
    price_range = 2,
    min_rating=3.5
)

print(result)
