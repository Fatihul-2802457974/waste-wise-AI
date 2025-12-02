"""
🤖 WASTE WISE AI - Advanced Predictor
AI System for Food Waste Reduction
"""

import datetime
import json
from dataclasses import dataclass
from typing import List, Dict

@dataclass
class Product:
    """Data class untuk produk"""
    id: str
    name: str
    category: str
    stock: int
    price: float
    expiry_date: str  # Format: YYYY-MM-DD
    daily_sales: int = 20
    
class WasteWiseAI:
    """Core AI System untuk Waste Wise"""
    
    def __init__(self):
        print("🤖 Waste Wise AI Initializing...")
        self.model_version = "1.0"
        
    def predict_waste(self, product: Product, days: int = 7) -> Dict:
        """Prediksi waste untuk produk"""
        
        predictions = []
        today = datetime.date.today()
        expiry = datetime.datetime.strptime(product.expiry_date, "%Y-%m-%d").date()
        
        total_predicted_sales = 0
        
        for i in range(days):
            current_date = today + datetime.timedelta(days=i)
            days_left = (expiry - current_date).days
            
            # AI Prediction Logic
            daily_prediction = self._ai_predict_daily(
                product.category, 
                days_left,
                current_date.weekday()
            )
            
            total_predicted_sales += daily_prediction
            
            # Waste Risk Calculation
            waste_risk = self._calculate_waste_risk(
                product.stock,
                total_predicted_sales,
                days_left
            )
            
            # Smart Recommendations
            recommendation = self._smart_recommendation(
                waste_risk, 
                days_left,
                daily_prediction
            )
            
            predictions.append({
                "date": current_date.strftime("%Y-%m-%d"),
                "day": current_date.strftime("%A"),
                "predicted_sales": daily_prediction,
                "days_until_expiry": max(0, days_left),
                "waste_risk_percent": waste_risk,
                "risk_level": self._get_risk_level(waste_risk),
                "recommendation": recommendation
            })
        
        # Overall Analysis
        potential_waste = max(0, product.stock - total_predicted_sales)
        potential_loss = potential_waste * product.price
        
        return {
            "product_id": product.id,
            "product_name": product.name,
            "total_predicted_sales": total_predicted_sales,
            "potential_waste": potential_waste,
            "potential_loss": potential_loss,
            "waste_percentage": (potential_waste / product.stock * 100) if product.stock > 0 else 0,
            "predictions": predictions,
            "ai_insights": self._generate_insights(predictions, potential_loss)
        }
    
    def _ai_predict_daily(self, category: str, days_left: int, weekday: int) -> int:
        """AI Logic untuk prediksi harian"""
        
        # Base sales by category
        category_base = {
            "fruits_vegetables": 45,
            "meat_fish": 35,
            "dairy": 40,
            "bakery": 55,
            "beverages": 70,
            "ready_to_eat": 60
        }
        
        # Day of week multiplier
        day_multiplier = [0.8, 0.9, 1.0, 1.0, 1.1, 1.3, 1.2][weekday]
        
        # Expiry effect multiplier
        if days_left <= 0:
            expiry_multiplier = 0.1
        elif days_left <= 1:
            expiry_multiplier = 0.4
        elif days_left <= 3:
            expiry_multiplier = 0.7
        elif days_left <= 7:
            expiry_multiplier = 0.9
        else:
            expiry_multiplier = 1.0
        
        # Category multiplier
        base = category_base.get(category, 40)
        
        # Calculate final prediction
        prediction = base * day_multiplier * expiry_multiplier
        
        # Add some randomness (simulating real-world variation)
        import random
        prediction *= random.uniform(0.9, 1.1)
        
        return max(5, int(prediction))  # Minimum 5 units
    
    def _calculate_waste_risk(self, stock: int, consumed: int, days_left: int) -> float:
        """Hitung persentase risiko waste"""
        remaining = max(0, stock - consumed)
        
        if stock == 0:
            return 0.0
        
        base_risk = (remaining / stock) * 100
        
        # Adjust based on expiry
        if days_left <= 0:
            return min(100, base_risk * 2)
        elif days_left <= 2:
            return min(100, base_risk * 1.5)
        
        return base_risk
    
    def _get_risk_level(self, risk_percent: float) -> str:
        """Tentukan level risiko"""
        if risk_percent >= 70:
            return "🚨 CRITICAL"
        elif risk_percent >= 50:
            return "⚠️ HIGH"
        elif risk_percent >= 30:
            return "🎯 MEDIUM"
        elif risk_percent >= 10:
            return "📊 LOW"
        else:
            return "✅ SAFE"
    
    def _smart_recommendation(self, risk: float, days_left: int, sales: int) -> Dict:
        """Rekomendasi pintar berdasarkan AI analysis"""
        
        if risk >= 70 or days_left <= 0:
            return {
                "action": "IMMEDIATE_ACTION",
                "discount": "70-90%",
                "priority": "URGENT",
                "message": "Donate or extreme discount needed"
            }
        elif risk >= 50 or days_left <= 2:
            return {
                "action": "DISCOUNT_HEAVY",
                "discount": "50-70%",
                "priority": "HIGH",
                "message": "Apply heavy discount today"
            }
        elif risk >= 30 or days_left <= 5:
            return {
                "action": "DISCOUNT_MODERATE",
                "discount": "30-50%",
                "priority": "MEDIUM",
                "message": "Create promotional bundle"
            }
        elif risk >= 10:
            return {
                "action": "DISCOUNT_LIGHT",
                "discount": "10-30%",
                "priority": "LOW",
                "message": "Small discount to boost sales"
            }
        else:
            return {
                "action": "MONITOR",
                "discount": "0-10%",
                "priority": "NONE",
                "message": "Continue normal operations"
            }
    
    def _generate_insights(self, predictions: List[Dict], potential_loss: float) -> List[str]:
        """Generate AI insights"""
        insights = []
        
        # Check for critical days
        critical_days = sum(1 for p in predictions if p['risk_level'] == '🚨 CRITICAL')
        if critical_days > 0:
            insights.append(f"⚠️ {critical_days} CRITICAL risk days detected")
        
        # Check expiry timeline
        expiry_soon = sum(1 for p in predictions if p['days_until_expiry'] <= 2)
        if expiry_soon > 2:
            insights.append(f"⏰ {expiry_soon} items expiring within 2 days")
        
        # Financial impact
        if potential_loss > 1000000:
            insights.append(f"💰 High financial risk: Rp {potential_loss:,.0f}")
        
        # Sales pattern
        weekday_sales = {}
        for p in predictions:
            day = p['day']
            weekday_sales[day] = weekday_sales.get(day, 0) + p['predicted_sales']
        
        best_day = max(weekday_sales.items(), key=lambda x: x[1])[0]
        insights.append(f"📈 Highest sales predicted on {best_day}")
        
        return insights

def display_results(results: Dict):
    """Tampilkan hasil analisis dengan format yang baik"""
    
    print(f"\n{'='*70}")
    print(f"📊 WASTE WISE AI ANALYSIS REPORT")
    print(f"{'='*70}")
    
    print(f"\n📦 PRODUCT: {results['product_name']}")
    print(f"   ID: {results['product_id']}")
    print(f"   Stock: {results.get('current_stock', 'N/A')} units")
    print(f"   Predicted Sales (7 days): {results['total_predicted_sales']} units")
    print(f"   Potential Waste: {results['potential_waste']} units")
    print(f"   Waste Percentage: {results['waste_percentage']:.1f}%")
    print(f"   Potential Loss: Rp {results['potential_loss']:,.0f}")
    
    print(f"\n🤖 AI INSIGHTS:")
    for insight in results['ai_insights']:
        print(f"   • {insight}")
    
    print(f"\n📅 DAILY PREDICTIONS:")
    print(f"{'Date':12} {'Day':10} {'Sales':8} {'Expiry':8} {'Risk':12} {'Action':25}")
    print(f"{'-'*85}")
    
    for pred in results['predictions'][:5]:  # Show first 5 days
        print(f"{pred['date']:12} {pred['day'][:9]:10} "
              f"{pred['predicted_sales']:8} {pred['days_until_expiry']:8} "
              f"{pred['risk_level']:12} {pred['recommendation']['message'][:24]:25}")

def main():
    """Main function"""
    print("=" * 70)
    print("🤖 WASTE WISE AI - Intelligent Food Waste Reduction")
    print("=" * 70)
    print("Version 2.0 | AI-Powered Predictions")
    print("=" * 70)
    
    # Initialize AI System
    ai = WasteWiseAI()
    
    # Sample products for demonstration
    products = [
        Product(
            id="WW-APP-001",
            name="Organic Apples",
            category="fruits_vegetables",
            stock=180,
            price=45000,
            expiry_date="2024-12-28",
            daily_sales=60
        ),
        Product(
            id="WW-MIL-001",
            name="Fresh Milk 1L",
            category="dairy",
            stock=95,
            price=28000,
            expiry_date="2024-12-29",
            daily_sales=45
        ),
        Product(
            id="WW-BRD-001",
            name="Artisan Bread",
            category="bakery",
            stock=120,
            price=35000,
            expiry_date="2024-12-27",  # Expiring soon
            daily_sales=70
        )
    ]
    
    print(f"\n🔍 Analyzing {len(products)} products...")
    
    total_potential_loss = 0
    total_potential_waste = 0
    
    for product in products:
        print(f"\n{'='*50}")
        print(f"📦 Analyzing: {product.name}")
        print(f"   Category: {product.category}")
        print(f"   Stock: {product.stock} units")
        print(f"   Price: Rp {product.price:,}")
        print(f"   Expiry: {product.expiry_date}")
        
        # Get AI predictions
        results = ai.predict_waste(product, 7)
        results['current_stock'] = product.stock
        
        # Display results
        display_results(results)
        
        # Accumulate totals
        total_potential_loss += results['potential_loss']
        total_potential_waste += results['potential_waste']
    
    # Store Summary
    print(f"\n{'='*70}")
    print("📈 STORE-WIDE SUMMARY")
    print(f"{'='*70}")
    print(f"Total Products Analyzed: {len(products)}")
    print(f"Total Potential Waste: {total_potential_waste:.0f} units")
    print(f"Total Potential Loss: Rp {total_potential_loss:,.0f}")
    print(f"Estimated Monthly Savings: Rp {total_potential_loss * 0.4:,.0f}")
    
    # Wise Recommendations
    print(f"\n💡 WASTE WISE RECOMMENDATIONS:")
    print("1. 🎯 Implement AI-powered dynamic pricing")
    print("2. 📦 Optimize inventory with predictive ordering")
    print("3. 🤝 Establish food rescue partnerships")
    print("4. 📊 Real-time dashboard for monitoring")
    print("5. 🚀 Automated discount recommendations")
    
    print(f"\n{'='*70}")
    print("♻️ WASTE WISE AI - Making Food Systems Sustainable")
    print(f"{'='*70}")

if __name__ == "__main__":
    main()