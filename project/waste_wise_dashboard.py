"""
🌐 WASTE WISE AI DASHBOARD
Web Dashboard for Real-time Monitoring
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import datetime

class WasteWiseDashboard(BaseHTTPRequestHandler):
    
    def do_GET(self):
        if self.path == '/':
            self._serve_html()
        elif self.path == '/api/data':
            self._serve_api_data()
        elif self.path == '/api/alert':
            self._serve_alerts()
        else:
            self.send_error(404)
    
    def _serve_html(self):
        """Serve main dashboard page"""
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        html = """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Waste Wise AI Dashboard</title>
            <style>
                * {
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                }
                
                body {
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    min-height: 100vh;
                    padding: 20px;
                }
                
                .container {
                    max-width: 1200px;
                    margin: 0 auto;
                }
                
                .header {
                    text-align: center;
                    color: white;
                    margin-bottom: 30px;
                    padding: 20px;
                }
                
                .header h1 {
                    font-size: 2.5rem;
                    margin-bottom: 10px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    gap: 15px;
                }
                
                .header p {
                    font-size: 1.1rem;
                    opacity: 0.9;
                }
                
                .dashboard-grid {
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                    gap: 20px;
                    margin-bottom: 30px;
                }
                
                .card {
                    background: white;
                    border-radius: 15px;
                    padding: 25px;
                    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
                    transition: transform 0.3s ease;
                }
                
                .card:hover {
                    transform: translateY(-5px);
                }
                
                .card-header {
                    display: flex;
                    align-items: center;
                    justify-content: space-between;
                    margin-bottom: 20px;
                    padding-bottom: 15px;
                    border-bottom: 2px solid #f0f0f0;
                }
                
                .card-title {
                    font-size: 1.3rem;
                    color: #333;
                    font-weight: 600;
                }
                
                .card-icon {
                    font-size: 1.8rem;
                }
                
                .stat-number {
                    font-size: 2.5rem;
                    font-weight: 700;
                    margin-bottom: 10px;
                }
                
                .stat-desc {
                    color: #666;
                    font-size: 0.9rem;
                }
                
                .critical { color: #e74c3c; }
                .high { color: #e67e22; }
                .medium { color: #f1c40f; }
                .low { color: #2ecc71; }
                
                .product-list {
                    list-style: none;
                }
                
                .product-item {
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                    padding: 12px 0;
                    border-bottom: 1px solid #eee;
                }
                
                .product-name {
                    font-weight: 500;
                }
                
                .product-risk {
                    padding: 5px 12px;
                    border-radius: 20px;
                    font-size: 0.8rem;
                    font-weight: 600;
                }
                
                .critical-bg { background: #ffeaea; }
                .high-bg { background: #fff3e0; }
                .medium-bg { background: #fffde7; }
                .low-bg { background: #e8f5e9; }
                
                .recommendation {
                    background: #e3f2fd;
                    padding: 15px;
                    border-radius: 10px;
                    margin-top: 15px;
                    border-left: 4px solid #2196f3;
                }
                
                .refresh-btn {
                    background: #4CAF50;
                    color: white;
                    border: none;
                    padding: 12px 25px;
                    border-radius: 25px;
                    font-size: 1rem;
                    cursor: pointer;
                    display: flex;
                    align-items: center;
                    gap: 10px;
                    margin: 20px auto;
                    transition: background 0.3s ease;
                }
                
                .refresh-btn:hover {
                    background: #45a049;
                }
                
                .footer {
                    text-align: center;
                    color: white;
                    margin-top: 40px;
                    opacity: 0.8;
                    font-size: 0.9rem;
                }
                
                .loading {
                    text-align: center;
                    padding: 20px;
                    color: #666;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🍎 Waste Wise AI Dashboard</h1>
                    <p>Real-time Food Waste Monitoring & AI-Powered Recommendations</p>
                </div>
                
                <div class="dashboard-grid">
                    <!-- Stats Card -->
                    <div class="card">
                        <div class="card-header">
                            <div class="card-title">📊 Today's Stats</div>
                            <div class="card-icon">📈</div>
                        </div>
                        <div class="stat-number critical" id="potentialLoss">Rp 0</div>
                        <div class="stat-desc">Potential Loss from Waste</div>
                        <div class="stat-number" id="productsAtRisk">0</div>
                        <div class="stat-desc">Products at High Risk</div>
                        <div class="stat-number low" id="estimatedSavings">Rp 0</div>
                        <div class="stat-desc">Estimated Monthly Savings</div>
                    </div>
                    
                    <!-- Risk Overview -->
                    <div class="card">
                        <div class="card-header">
                            <div class="card-title">⚠️ Risk Overview</div>
                            <div class="card-icon">🚨</div>
                        </div>
                        <ul class="product-list" id="riskList">
                            <div class="loading">Loading risk data...</div>
                        </ul>
                    </div>
                    
                    <!-- Recommendations -->
                    <div class="card">
                        <div class="card-header">
                            <div class="card-title">💡 AI Recommendations</div>
                            <div class="card-icon">🤖</div>
                        </div>
                        <div id="recommendations">
                            <div class="loading">Loading recommendations...</div>
                        </div>
                    </div>
                </div>
                
                <!-- Products Table -->
                <div class="card">
                    <div class="card-header">
                        <div class="card-title">📦 Product Inventory</div>
                        <div class="card-icon">🛒</div>
                    </div>
                    <div id="productsTable">
                        <div class="loading">Loading product data...</div>
                    </div>
                </div>
                
                <button class="refresh-btn" onclick="loadDashboardData()">
                    🔄 Refresh Data
                </button>
                
                <div class="footer">
                    <p>♻️ Waste Wise AI | Making Food Systems Sustainable | Real-time Monitoring</p>
                    <p>Last updated: <span id="lastUpdate">--:--:--</span></p>
                </div>
            </div>
            
            <script>
                function formatCurrency(amount) {
                    return 'Rp ' + amount.toLocaleString('id-ID');
                }
                
                function loadDashboardData() {
                    // Load stats data
                    fetch('/api/data')
                        .then(response => response.json())
                        .then(data => {
                            document.getElementById('potentialLoss').textContent = 
                                formatCurrency(data.potential_loss);
                            document.getElementById('productsAtRisk').textContent = 
                                data.high_risk_count;
                            document.getElementById('estimatedSavings').textContent = 
                                formatCurrency(data.estimated_savings);
                            
                            // Update risk list
                            const riskList = document.getElementById('riskList');
                            riskList.innerHTML = data.products.map(product => `
                                <li class="product-item">
                                    <span class="product-name">${product.name}</span>
                                    <span class="product-risk ${product.risk_level}-bg">
                                        ${product.risk_level}
                                    </span>
                                </li>
                            `).join('');
                            
                            // Update recommendations
                            const recs = document.getElementById('recommendations');
                            recs.innerHTML = data.recommendations.map(rec => `
                                <div class="recommendation">
                                    ${rec}
                                </div>
                            `).join('');
                            
                            // Update products table
                            const table = document.getElementById('productsTable');
                            table.innerHTML = `
                                <div style="overflow-x: auto;">
                                    <table style="width: 100%; border-collapse: collapse;">
                                        <thead>
                                            <tr style="background: #f5f5f5;">
                                                <th style="padding: 12px; text-align: left;">Product</th>
                                                <th style="padding: 12px; text-align: left;">Category</th>
                                                <th style="padding: 12px; text-align: left;">Stock</th>
                                                <th style="padding: 12px; text-align: left;">Price</th>
                                                <th style="padding: 12px; text-align: left;">Expiry</th>
                                                <th style="padding: 12px; text-align: left;">Risk</th>
                                            </tr>
                                        </thead>
                                        <tbody>
                                            ${data.products.map(product => `
                                                <tr style="border-bottom: 1px solid #eee;">
                                                    <td style="padding: 12px;">${product.name}</td>
                                                    <td style="padding: 12px;">${product.category}</td>
                                                    <td style="padding: 12px;">${product.stock} units</td>
                                                    <td style="padding: 12px;">${formatCurrency(product.price)}</td>
                                                    <td style="padding: 12px;">${product.expiry_days} days</td>
                                                    <td style="padding: 12px;">
                                                        <span class="product-risk ${product.risk_level}-bg">
                                                            ${product.risk_level}
                                                        </span>
                                                    </td>
                                                </tr>
                                            `).join('')}
                                        </tbody>
                                    </table>
                                </div>
                            `;
                            
                            // Update timestamp
                            document.getElementById('lastUpdate').textContent = 
                                new Date().toLocaleTimeString();
                        });
                }
                
                // Load data on page load
                document.addEventListener('DOMContentLoaded', loadDashboardData);
                
                // Auto-refresh every 30 seconds
                setInterval(loadDashboardData, 30000);
            </script>
        </body>
        </html>
        """
        self.wfile.write(html.encode('utf-8'))
    
    def _serve_api_data(self):
        """Serve API data for dashboard"""
        # Sample data (in real app, this would come from database)
        data = {
            "potential_loss": 2750000,
            "high_risk_count": 2,
            "estimated_savings": 1100000,
            "products": [
                {
                    "name": "Organic Apples",
                    "category": "Fruits",
                    "stock": 180,
                    "price": 45000,
                    "expiry_days": 3,
                    "risk_level": "critical"
                },
                {
                    "name": "Fresh Milk 1L",
                    "category": "Dairy",
                    "stock": 95,
                    "price": 28000,
                    "expiry_days": 2,
                    "risk_level": "high"
                },
                {
                    "name": "Artisan Bread",
                    "category": "Bakery",
                    "stock": 120,
                    "price": 35000,
                    "expiry_days": 1,
                    "risk_level": "critical"
                },
                {
                    "name": "Chicken Breast",
                    "category": "Meat",
                    "stock": 75,
                    "price": 65000,
                    "expiry_days": 5,
                    "risk_level": "medium"
                },
                {
                    "name": "Mineral Water",
                    "category": "Beverages",
                    "stock": 200,
                    "price": 8000,
                    "expiry_days": 30,
                    "risk_level": "low"
                }
            ],
            "recommendations": [
                "🚨 Apply 70% discount on Artisan Bread - expires tomorrow",
                "⚠️ Create bundle package for Organic Apples (3 days left)",
                "🎯 Implement dynamic pricing for high-risk products",
                "🤝 Contact food bank for potential donations"
            ]
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))
    
    def _serve_alerts(self):
        """Serve real-time alerts"""
        alerts = {
            "alerts": [
                {
                    "type": "critical",
                    "message": "Artisan Bread expiring in 1 day",
                    "product": "Artisan Bread",
                    "action": "Apply 70% discount immediately"
                },
                {
                    "type": "warning",
                    "message": "Low sales predicted for Organic Apples",
                    "product": "Organic Apples",
                    "action": "Create promotional bundle"
                }
            ],
            "timestamp": datetime.datetime.now().isoformat()
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(alerts).encode('utf-8'))

def run_server(port=8080):
    """Run the Waste Wise AI Dashboard server"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, WasteWiseDashboard)
    
    print("=" * 70)
    print("🌐 WASTE WISE AI DASHBOARD")
    print("=" * 70)
    print(f"Server running at: http://localhost:{port}")
    print("Dashboard features:")
    print("📊 Real-time waste monitoring")
    print("🚨 AI-powered alerts")
    print("💡 Smart recommendations")
    print("📱 Responsive web interface")
    print("=" * 70)
    print("Press Ctrl+C to stop the server")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped")

if __name__ == "__main__":
    run_server()