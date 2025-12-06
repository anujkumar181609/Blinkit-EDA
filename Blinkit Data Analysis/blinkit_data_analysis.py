import pandas as pd 
import matplotlib.pyplot as plt

#importing file
df= pd.read_csv('blinkit_dataset.csv')

#remove missing values
df= df.dropna(subset=['product_id','product_name','category','brand','price','discount_pct','final_price','rating','num_reviews','delivery_time_min','city','seller','stock','sold_quantity','profit_margin_pct','is_organic','packaging_type','weight_g','shelf_life_days','reorder_level','demand_index','date_added','expiry_date','offer_type','delivery_status'])


#Category Distribution
cat= df.groupby('category')['product_name'].count()
plt.barh(cat.index, cat.values,color='#1E90FF')
plt.title('Product Distribution by Category')
plt.ylabel('Categories')
plt.xlabel('Number of Products')
plt.tight_layout()
plt.savefig('Product Distribution by Category.png', dpi=300,bbox_inches='tight')
plt.show()


#top 10 brands
bran= df['brand'].value_counts().head(10)
plt.barh(bran.index, bran.values,color='#00CED1')
plt.title('Top 10 Brands on Blinkit')
plt.xlabel('Count')
plt.ylabel('Brand Names')
plt.tight_layout()
plt.savefig('Top 10 Brands on Blinkit.png', dpi=300,bbox_inches='tight')
plt.show()


#price distribution
plt.hist(df['price'], bins=30, edgecolor='black',color='#87CEFA')
plt.title('Price Distribution')
plt.xlabel('Price (INR)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('Price Distribution.png', dpi=300,bbox_inches='tight')
plt.show()


#Average Delivery Time by Category
average= df.groupby('category')['delivery_time_min'].mean().sort_values()
plt.barh(average.index, average.values,color='#1E90FF')
plt.title('Average Delivery Time by Category')
plt.ylabel('Category')
plt.xlabel('Delivery Time (minutes)')
plt.tight_layout()
plt.savefig('Average Delivery Time by Category.png', dpi=300,bbox_inches='tight')
plt.show()


#rating distribution
plt.hist(df['rating'], bins=30, edgecolor='black', color='#00CED1')
plt.title('Product Ratings Distribution')
plt.xlabel('Ratings')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('Product Ratings Distribution.png', dpi=300,bbox_inches='tight')
plt.show()


#Discount vs Final Price (Scatter Plot)
plt.scatter(df['discount_pct'], df['final_price'], alpha=0.5,color='#1E90FF')
plt.title('Discount Percentage vs Final Price')
plt.xlabel('Discount (%)')
plt.ylabel('Final Price')
plt.tight_layout()
plt.savefig('Discount Percentage vs Final Price.png', dpi=300,bbox_inches='tight')
plt.show()

#Organic vs Non-Organic Product Count
pdt= df['is_organic'].value_counts()
plt.pie(pdt.values, labels=['Non-Organic', 'Organic'], autopct='%1.1f%%', colors=['#00CED1', '#87CEFA'])
plt.title('Organic vs Non-Organic Products')
plt.tight_layout()
plt.savefig('Organic vs Non-Organic Products.png', dpi=300,bbox_inches='tight')
plt.show()


#Top 10 Most Reviewed Products
mrp= df.groupby('product_name')['num_reviews'].mean().sort_values().tail(10)
plt.title('Top 10 Most Reviewed Products')
plt.barh(mrp.index, mrp.values,color='#1E90FF')
plt.ylabel('Product Names')
plt.xlabel('Number of Reviews')
plt.tight_layout()
plt.savefig('Top 10 Most Reviewed Products.png', dpi=300,bbox_inches='tight')
plt.show()


#Delivery Status (On-time vs Delayed)
ds=df['delivery_status'].value_counts()
plt.pie(ds.values, labels=ds.index, autopct='%1.1f%%', colors=['#87CEFA', '#00CED1'])
plt.title('Delivery Status (On-time vs Delayed)')
plt.tight_layout()
plt.savefig('MDelivery Status (On-time vs Delayed).png', dpi=300,bbox_inches='tight')
plt.show()