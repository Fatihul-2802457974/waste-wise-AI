"""
WASTE WISE AI 🍎
Aplikasi AI untuk mengurangi food waste di supermarket dan mall
"""

print("=" * 60)
print("🚀 WASTE WISE AI SYSTEM")
print("=" * 60)

def analyze_products():
    """Analisis produk dan prediksi waste"""
    
    # Data produk contoh
    products = [
        {"id": "P001", "name": "Apple Fuji", "category": "Fruits", 
         "stock": 150, "price": 35000, "expiry_days": 3},
        {"id": "P002", "name": "Fresh Milk", "category": "Dairy", 
         "stock": 80, "price": 25000, "expiry_days": 2},
        {"id": "P003", "name": "Chicken Breast", "category": "Meat", 
         "stock": 50, "price": 65000, "expiry_days": 5},
        {"id": "P004", "name": "Whole Bread", "category": "Bakery", 
         "stock": 100, "price": 18000, "expiry_days": 1},
    ]
    
    print("\n📦 PRODUCT INVENTORY:")
    print("-" * 50)
    
    total_waste_value = 0
    high_risk_count = 0
    
    for product in products:
        # Hitung risiko waste
        if product['expiry_days'] <= 1:
            risk = "🚨 HIGH"
            discount = "50-70%"
            action = "FLASH SALE / DONATION"
            high_risk_count += 1
        elif product['expiry_days'] <= 3:
            risk = "⚠️ MEDIUM"
            discount = "30-50%"
            action = "DISCOUNT IMMEDIATELY"
        else:
            risk = "✅ LOW"
            discount = "0-20%"
            action = "MONITOR"
        
        # Hitung potensi kerugian
        waste_estimate = product['stock'] * 0.3  # Asumsi 30% waste
        potential_loss = waste_estimate * product['price']
        total_waste_value += potential_loss
        
        # Tampilkan hasil
        print(f"\n{product['name']} ({product['category']})")
        print(f"  Stock: {product['stock']} units")
        print(f"  Price: Rp {product['price']:,}")
        print(f"  Expires in: {product['expiry_days']} days")
        print(f"  Risk Level: {risk}")
        print(f"  Recommended Discount: {discount}")
        print(f"  Action: {action}")
        print(f"  Potential Loss: Rp {potential_loss:,.0f}")
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 WASTE WISE AI SUMMARY")
    print("=" * 60)
    print(f"Total Products Analyzed: {len(products)}")
    print(f"High Risk Products: {high_risk_count}")
    print(f"Total Potential Loss: Rp {total_waste_value:,.0f}")
    print(f"Estimated Monthly Savings: Rp {total_waste_value * 0.5:,.0f}")
    
    # Recommendations
    print("\n💡 WISE RECOMMENDATIONS:")
    print("1. Apply dynamic pricing based on expiry dates")
    print("2. Create bundle packages for high-risk items")
    print("3. Partner with food banks for donations")
    print("4. Optimize inventory ordering system")
    
    print("\n✅ Analysis completed by Waste Wise AI")

def main():
    analyze_products()
    print("\n" + "=" * 60)
    print("♻️ REDUCE WASTE, SAVE MONEY, HELP THE PLANET")
    print("=" * 60)

if __name__ == "__main__":
    main()