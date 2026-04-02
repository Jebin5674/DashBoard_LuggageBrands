import pandas as pd
import os

os.makedirs('data_cleaned', exist_ok=True)


print("Merging Product Data...")
try:
    
    df1 = pd.read_csv("data_raw/Bag-Data-1.csv", encoding='latin1')
    df2 = pd.read_csv("data_raw/Bag-Data-2.csv", encoding='latin1')
    df3 = pd.read_csv("data_raw/Bag-Data-3.csv", encoding='latin1')

    def standardize(df):
        
        df.columns = df.columns.str.strip()
        

        cols = {}
        if 'data8' in df.columns: cols['data8'] = 'Brand'
        if 'data2' in df.columns: cols['data2'] = 'Title'
        if 'price' in df.columns: cols['price'] = 'Selling_Price'
        if 'image' in df.columns: cols['image'] = 'Image_URL'
        

        return df.rename(columns=cols)[list(cols.values())]


    master = pd.concat([standardize(df1), standardize(df2), standardize(df3)], ignore_index=True)
    
    master['Selling_Price'] = master['Selling_Price'].astype(str).str.replace(r'[^\d.]', '', regex=True)
    master['Selling_Price'] = pd.to_numeric(master['Selling_Price'], errors='coerce') 

    
    master['Brand'] = master['Brand'].fillna("Unknown")

    master.to_csv("data_cleaned/master_products.csv", index=False)
    print("Master Product list saved!")

except Exception as e:
    print(f"Error in products: {e}")


print("Processing Reviews...")
try:
    reviews_df = pd.read_csv("data_raw/Bag-Reviews.csv")
    reviews_df.columns = reviews_df.columns.str.strip()
    
    clean_rev = pd.DataFrame()

    if 'data5' in reviews_df.columns:
        clean_rev['Review_Text'] = reviews_df['data5']
        
        from textblob import TextBlob
        clean_rev['Sentiment_Score'] = clean_rev['Review_Text'].apply(lambda x: TextBlob(str(x)).sentiment.polarity)
        clean_rev['Sentiment_Label'] = clean_rev['Sentiment_Score'].apply(lambda x: 'Positive' if x > 0.1 else ('Negative' if x < -0.1 else 'Neutral'))
        
        clean_rev.to_csv("data_cleaned/processed_reviews.csv", index=False)
        print("Processed reviews saved!")
    else:
        print("Could not find 'data5' in Bag-Reviews.csv")

except Exception as e:
    print(f"Error processing reviews: {e}")