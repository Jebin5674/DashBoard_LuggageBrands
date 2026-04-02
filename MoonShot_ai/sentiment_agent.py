import pandas as pd

def generate_agent_insights():

    products = pd.read_csv("data_cleaned/master_products.csv")
    reviews = pd.read_csv("data_cleaned/processed_reviews.csv")

    insights = []


    avg_price = products['Selling_Price'].mean()
    neg_reviews = reviews[reviews['Sentiment_Score'] < -0.2]
    
    insights.append(f"AGENT INSIGHT: Found {len(neg_reviews)} critical quality complaints. "
                    f"Despite high discounts, the average market price remains at ₹{avg_price:.0f}, "
                    f"suggesting customers are paying for 'Premium' but receiving 'Value' quality.")


    keywords = ['wheel', 'zipper', 'handle', 'sturdy', 'color']
    for word in keywords:
        count = reviews['Review_Text'].str.contains(word, case=False).sum()
        if count > 5:
            insights.append(f"ANOMALY DETECTED: The word '{word}' appears in {count} reviews. "
                            f"This indicates '{word}' is a primary decision factor for customers in this segment.")

    return insights

if __name__ == "__main__":
    print(generate_agent_insights())