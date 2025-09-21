# Customer Insights & Sentiment Analytics Platform  

A project analyzing **10,000+ Amazon-style product reviews** using Python NLP to extract sentiment and trends.  

## Features  
- Sentiment analysis using TextBlob & VADER  
- Data cleaning and preprocessing with Pandas  
- Visualizations: Sentiment distribution, sentiment vs rating, trends over time  
- Exported data for BI dashboards (Power BI/Tableau)  

## Tech Stack  
Python, Pandas, Matplotlib, NLTK/TextBlob, Power BI  

## Results  
- Identified product-level sentiment trends  
- Built BI dashboard for interactive exploration  
- Demonstrated ability to process & analyze customer feedback data at scale  

---  
**Author:** Ayush Pant  
---

### 🚀 AWS Integration (Optional)
- **S3 Upload:** Use `aws_integration.upload_to_s3()` to send processed data to S3.  
- **Lambda Handler:** `aws_integration.lambda_handler` included as an entry point for AWS Lambda.  
- Extend with Amazon Comprehend for advanced NLP at scale.  

⚡ This makes the project **cloud-ready** even if you only run it locally.
