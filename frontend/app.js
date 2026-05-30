// Backend API base URL
const API_BASE = 'http://localhost:8003';

// Chart instances
let charts = {};

// Initialize dashboard
document.addEventListener('DOMContentLoaded', async () => {
    // Initialize Lucide icons
    lucide.createIcons();
    
    // Setup navigation
    setupNavigation();
    
    // Fetch initial data
    await fetchDashboardData();
});

// Setup sidebar navigation
function setupNavigation() {
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = link.getAttribute('href').substring(1);
            const targetSection = document.getElementById(targetId);
            
            if (targetSection) {
                // Smooth scroll to section
                targetSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
                
                // Update active state
                navLinks.forEach(l => l.classList.remove('active'));
                link.classList.add('active');
            }
        });
    });
    
    // Update active state on scroll
    const sections = document.querySelectorAll('.content-section');
    const mainContent = document.querySelector('.main-content');
    
    mainContent.addEventListener('scroll', () => {
        let current = '';
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.clientHeight;
            
            if (mainContent.scrollTop >= sectionTop - 200) {
                current = section.getAttribute('id');
            }
        });
        
        navLinks.forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href').substring(1) === current) {
                link.classList.add('active');
            }
        });
    });
}

// Fetch all dashboard data
async function fetchDashboardData() {
    try {
        // Check API health
        await checkApiHealth();
        
        // Fetch stats and charts in parallel
        const [stats, chartsData] = await Promise.all([
            fetchStats(),
            fetchCharts()
        ]);
        
        // Update UI with stats
        updateKPIs(stats);
        
        // Render charts
        renderCharts(chartsData);
        
        // Update business insights
        updateBusinessInsights(stats, chartsData);
        
        // Fetch transactions
        await fetchTransactions();
        
        // Hide loading overlay
        hideLoading();
        
    } catch (error) {
        console.error('Error fetching dashboard data:', error);
        showError(error.message);
    }
}

// Check API health
async function checkApiHealth() {
    try {
        const response = await fetch(`${API_BASE}/health`);
        const data = await response.json();
        
        const apiStatus = document.getElementById('apiStatus');
        
        if (data.status === 'healthy') {
            apiStatus.classList.add('healthy');
            apiStatus.classList.remove('unhealthy');
            apiStatus.querySelector('span').textContent = 'API: Healthy';
        } else {
            apiStatus.classList.add('unhealthy');
            apiStatus.classList.remove('healthy');
            apiStatus.querySelector('span').textContent = 'API: Unhealthy';
        }
    } catch (error) {
        const apiStatus = document.getElementById('apiStatus');
        apiStatus.classList.add('unhealthy');
        apiStatus.classList.remove('healthy');
        apiStatus.querySelector('span').textContent = 'API: Offline';
    }
}

// Fetch stats
async function fetchStats() {
    const response = await fetch(`${API_BASE}/stats`);
    if (!response.ok) throw new Error('Failed to fetch stats');
    return response.json();
}

// Fetch charts data
async function fetchCharts() {
    const response = await fetch(`${API_BASE}/charts`);
    if (!response.ok) throw new Error('Failed to fetch charts');
    return response.json();
}

// Fetch transactions
async function fetchTransactions(filters = {}) {
    try {
        const queryParams = new URLSearchParams();
        if (filters.country) queryParams.append('country', filters.country);
        if (filters.month) queryParams.append('month', filters.month);
        if (filters.product) queryParams.append('product', filters.product);
        if (filters.customer_type) queryParams.append('customer_type', filters.customer_type);
        queryParams.append('limit', '10');
        
        const response = await fetch(`${API_BASE}/transactions?${queryParams}`);
        if (!response.ok) throw new Error('Failed to fetch transactions');
        const data = await response.json();
        
        updateTransactionsTable(data);
    } catch (error) {
        console.error('Error fetching transactions:', error);
        document.getElementById('transactionsBody').innerHTML = `
            <tr>
                <td colspan="7" class="loading-row">Failed to load transactions</td>
            </tr>
        `;
    }
}

// Update KPI cards
function updateKPIs(stats) {
    document.getElementById('totalRevenue').textContent = `£${stats.total_revenue.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
    document.getElementById('totalOrders').textContent = stats.total_orders.toLocaleString();
    document.getElementById('productsSold').textContent = stats.total_products_sold.toLocaleString();
    document.getElementById('totalCustomers').textContent = stats.total_customers.toLocaleString();
    document.getElementById('avgOrderValue').textContent = `£${stats.average_order_value.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
    document.getElementById('topCountry').textContent = stats.top_country;
}

// Render all charts
function renderCharts(chartsData) {
    // Monthly Revenue Chart
    createLineChart('monthlyRevenueChart', chartsData.monthly_revenue, 'Date', 'Revenue', 'Revenue (£)');
    
    // Monthly Orders Chart
    createBarChart('monthlyOrdersChart', chartsData.monthly_orders, 'Date', 'Orders', 'Orders');
    
    // Top Countries Chart
    createHorizontalBarChart('topCountriesChart', chartsData.top_countries, 'country', 'revenue', 'Revenue (£)');
    
    // Top Products by Revenue Chart
    createHorizontalBarChart('topProductsRevenueChart', chartsData.top_products_revenue, 'product', 'revenue', 'Revenue (£)');
    
    // Top Products by Quantity Chart
    createHorizontalBarChart('topProductsQuantityChart', chartsData.top_products_quantity, 'product', 'quantity', 'Quantity');
    
    // Revenue by Hour Chart
    createBarChart('revenueByHourChart', chartsData.revenue_by_hour, 'hour', 'revenue', 'Revenue (£)');
    
    // Customer Type Breakdown Chart
    createPieChart('customerTypeChart', chartsData.customer_type_breakdown, 'type', 'count');
    
    // Average Order Value Trend Chart
    createLineChart('avgOrderValueChart', chartsData.average_order_value_trend, 'Date', 'average_order_value', 'Avg Order Value (£)');
}

// Create line chart
function createLineChart(canvasId, data, xKey, yKey, yLabel) {
    const ctx = document.getElementById(canvasId).getContext('2d');
    
    if (charts[canvasId]) {
        charts[canvasId].destroy();
    }
    
    charts[canvasId] = new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.map(item => item[xKey]),
            datasets: [{
                label: yLabel,
                data: data.map(item => item[yKey]),
                borderColor: '#3b82f6',
                backgroundColor: 'rgba(59, 130, 246, 0.1)',
                borderWidth: 2,
                fill: true,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            }
        }
    });
}

// Create bar chart
function createBarChart(canvasId, data, xKey, yKey, yLabel) {
    const ctx = document.getElementById(canvasId).getContext('2d');
    
    if (charts[canvasId]) {
        charts[canvasId].destroy();
    }
    
    charts[canvasId] = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.map(item => item[xKey]),
            datasets: [{
                label: yLabel,
                data: data.map(item => item[yKey]),
                backgroundColor: 'rgba(59, 130, 246, 0.8)',
                borderColor: '#3b82f6',
                borderWidth: 1,
                borderRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            }
        }
    });
}

// Create horizontal bar chart
function createHorizontalBarChart(canvasId, data, xKey, yKey, yLabel) {
    const ctx = document.getElementById(canvasId).getContext('2d');
    
    if (charts[canvasId]) {
        charts[canvasId].destroy();
    }
    
    charts[canvasId] = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.map(item => item[xKey]),
            datasets: [{
                label: yLabel,
                data: data.map(item => item[yKey]),
                backgroundColor: 'rgba(59, 130, 246, 0.8)',
                borderColor: '#3b82f6',
                borderWidth: 1,
                borderRadius: 4
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                x: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    }
                },
                y: {
                    grid: {
                        display: false
                    }
                }
            }
        }
    });
}

// Create pie chart
function createPieChart(canvasId, data, xKey, yKey) {
    const ctx = document.getElementById(canvasId).getContext('2d');
    
    if (charts[canvasId]) {
        charts[canvasId].destroy();
    }
    
    const colors = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899', '#06b6d4', '#84cc16'];
    
    charts[canvasId] = new Chart(ctx, {
        type: 'pie',
        data: {
            labels: data.map(item => item[xKey]),
            datasets: [{
                data: data.map(item => item[yKey]),
                backgroundColor: colors.slice(0, data.length),
                borderWidth: 2,
                borderColor: '#ffffff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
}

// Update business insights
function updateBusinessInsights(stats, chartsData) {
    const topCountry = chartsData.top_countries[0];
    const topProduct = chartsData.top_products_revenue[0];
    const peakMonth = chartsData.monthly_revenue.reduce((max, item) => 
        item.Revenue > max.Revenue ? item : max
    );
    
    const knownCustomers = chartsData.customer_type_breakdown.find(item => item.type === 'Known Customer');
    const unknownCustomers = chartsData.customer_type_breakdown.find(item => item.type === 'Unknown Customer');
    const totalCustomers = chartsData.customer_type_breakdown.reduce((sum, item) => sum + item.count, 0);
    
    document.getElementById('bestCountry').textContent = 
        `${topCountry?.country || 'N/A'} - £${topCountry?.revenue?.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 }) || '0'}`;
    
    document.getElementById('topProduct').textContent = 
        `${topProduct?.product || 'N/A'} - £${topProduct?.revenue?.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 }) || '0'}`;
    
    document.getElementById('peakMonth').textContent = 
        `${peakMonth?.Date || 'N/A'} - £${peakMonth?.Revenue?.toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 }) || '0'}`;
    
    const unknownPercentage = totalCustomers > 0 ? 
        ((unknownCustomers?.count || 0) / totalCustomers * 100).toFixed(1) : '0';
    
    document.getElementById('customerBehavior').textContent = 
        `${knownCustomers?.count || 0} Known vs ${unknownCustomers?.count || 0} Unknown (${unknownPercentage}% unknown)`;
    
    // Update recommendations
    const recommendations = [
        'Focus marketing efforts on the top-performing country to maximize ROI',
        'Consider loyalty programs to convert unknown customers to known customers',
        'Analyze seasonal patterns from peak month to optimize inventory management',
        'Bundle top-selling products with complementary items to increase average order value',
        'Implement targeted promotions during off-peak hours to boost revenue'
    ];
    
    const recommendationsList = document.getElementById('recommendationsList');
    recommendationsList.innerHTML = recommendations.map(rec => `<li>${rec}</li>`).join('');
}

// Update transactions table
function updateTransactionsTable(data) {
    const tbody = document.getElementById('transactionsBody');
    document.getElementById('transactionCount').textContent = `Showing ${data.transactions.length} of ${data.total_count} transactions`;
    
    if (data.transactions.length === 0) {
        tbody.innerHTML = `
            <tr>
                <td colspan="7" class="loading-row">No transactions found</td>
            </tr>
        `;
        return;
    }
    
    tbody.innerHTML = data.transactions.map(transaction => `
        <tr>
            <td>${transaction.InvoiceNo}</td>
            <td>${transaction.Description.substring(0, 30)}${transaction.Description.length > 30 ? '...' : ''}</td>
            <td>${transaction.Quantity}</td>
            <td>£${transaction.UnitPrice.toFixed(2)}</td>
            <td>£${transaction.Revenue.toFixed(2)}</td>
            <td>${transaction.Country}</td>
            <td>${transaction.Customer_Type}</td>
        </tr>
    `).join('');
}

// Apply filters
function applyFilters() {
    const filters = {
        country: document.getElementById('countryFilter').value,
        month: document.getElementById('monthFilter').value,
        product: document.getElementById('productFilter').value,
        customer_type: document.getElementById('customerTypeFilter').value
    };
    
    fetchTransactions(filters);
}

// Clear filters
function clearFilters() {
    document.getElementById('countryFilter').value = '';
    document.getElementById('monthFilter').value = '';
    document.getElementById('productFilter').value = '';
    document.getElementById('customerTypeFilter').value = '';
    
    fetchTransactions();
}

// Hide loading overlay
function hideLoading() {
    document.getElementById('loadingOverlay').classList.add('hidden');
}

// Show error overlay
function showError(message) {
    document.getElementById('loadingOverlay').classList.add('hidden');
    document.getElementById('errorMessage').textContent = message;
    document.getElementById('errorOverlay').classList.remove('hidden');
}

// Retry connection
function retryConnection() {
    document.getElementById('errorOverlay').classList.add('hidden');
    document.getElementById('loadingOverlay').classList.remove('hidden');
    fetchDashboardData();
}
