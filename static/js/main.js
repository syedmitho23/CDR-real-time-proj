// ===== Global Helper Functions =====

/**
 * Show toast notification
 */
function showToast(message, type = 'info', duration = 3000) {
    const toast = document.createElement('div');
    toast.className = `alert alert-${type}`;
    toast.innerHTML = `
        <span>${message}</span>
        <span class="close" onclick="this.parentElement.remove()">&times;</span>
    `;
    
    const mainContent = document.querySelector('.main-content');
    if (mainContent) {
        mainContent.insertBefore(toast, mainContent.firstChild);
    }
    
    if (duration) {
        setTimeout(() => toast.remove(), duration);
    }
}

/**
 * Format currency
 */
function formatCurrency(amount) {
    return '$' + parseFloat(amount).toFixed(2);
}

/**
 * Format date
 */
function formatDate(dateString) {
    return new Date(dateString).toLocaleDateString();
}

/**
 * Format time
 */
function formatTime(dateString) {
    return new Date(dateString).toLocaleTimeString();
}

/**
 * Validate email
 */
function validateEmail(email) {
    const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return regex.test(email);
}

/**
 * Show loading spinner
 */
function showLoading(message = 'Loading...') {
    const div = document.createElement('div');
    div.className = 'alert alert-info';
    div.innerHTML = `<span>${message}</span>`;
    return div;
}

/**
 * Debounce function
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Fetch with error handling
 */
async function fetchWithError(url, options = {}) {
    try {
        const response = await fetch(url, options);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || data.message || 'An error occurred');
        }
        
        return data;
    } catch (error) {
        showToast('Error: ' + error.message, 'error');
        throw error;
    }
}

/**
 * CSV Reader Helper
 */
class CSVReader {
    static async readFile(file) {
        return new Promise((resolve, reject) => {
            const reader = new FileReader();
            reader.onload = (e) => {
                resolve(e.target.result);
            };
            reader.onerror = reject;
            reader.readAsText(file);
        });
    }

    static parseCSV(csvContent) {
        const lines = csvContent.trim().split('\n');
        const headers = lines[0].split(',').map(h => h.trim());
        const data = [];

        for (let i = 1; i < lines.length; i++) {
            if (lines[i].trim()) {
                const values = lines[i].split(',');
                const row = {};
                headers.forEach((header, index) => {
                    row[header] = values[index]?.trim() || '';
                });
                data.push(row);
            }
        }

        return { headers, data };
    }
}

/**
 * Chart helper using canvas
 */
class SimpleChart {
    static drawLineChart(canvasId, data, options = {}) {
        const canvas = document.getElementById(canvasId);
        if (!canvas) return;

        const ctx = canvas.getContext('2d');
        const width = canvas.width;
        const height = canvas.height;

        // Clear canvas
        ctx.fillStyle = '#fff';
        ctx.fillRect(0, 0, width, height);

        // Draw axes
        ctx.strokeStyle = '#ccc';
        ctx.beginPath();
        ctx.moveTo(50, 10);
        ctx.lineTo(50, height - 40);
        ctx.lineTo(width - 10, height - 40);
        ctx.stroke();

        if (data.length < 2) return;

        const minX = Math.min(...data.map(d => d.x));
        const maxX = Math.max(...data.map(d => d.x));
        const minY = Math.min(...data.map(d => d.y));
        const maxY = Math.max(...data.map(d => d.y));

        const xRange = maxX - minX || 1;
        const yRange = maxY - minY || 1;

        const plotWidth = width - 60;
        const plotHeight = height - 50;

        // Draw line
        ctx.strokeStyle = '#667eea';
        ctx.lineWidth = 2;
        ctx.beginPath();

        data.forEach((point, index) => {
            const x = 50 + ((point.x - minX) / xRange) * plotWidth;
            const y = height - 40 - ((point.y - minY) / yRange) * plotHeight;

            if (index === 0) {
                ctx.moveTo(x, y);
            } else {
                ctx.lineTo(x, y);
            }
        });

        ctx.stroke();

        // Draw points
        ctx.fillStyle = '#667eea';
        data.forEach((point) => {
            const x = 50 + ((point.x - minX) / xRange) * plotWidth;
            const y = height - 40 - ((point.y - minY) / yRange) * plotHeight;
            ctx.beginPath();
            ctx.arc(x, y, 3, 0, Math.PI * 2);
            ctx.fill();
        });
    }
}

/**
 * Form validator
 */
class FormValidator {
    static validateEmail(email) {
        return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    }

    static validatePassword(password) {
        return password.length >= 6;
    }

    static validatePhone(phone) {
        return /^[0-9\s\-\+\(\)]{10,}$/.test(phone);
    }

    static validate(formData, rules) {
        const errors = {};

        Object.keys(rules).forEach(field => {
            const value = formData[field];
            const rule = rules[field];

            if (rule.required && (!value || value.trim() === '')) {
                errors[field] = `${field} is required`;
            } else if (rule.email && value && !this.validateEmail(value)) {
                errors[field] = 'Invalid email format';
            } else if (rule.minLength && value && value.length < rule.minLength) {
                errors[field] = `${field} must be at least ${rule.minLength} characters`;
            } else if (rule.custom && !rule.custom(value)) {
                errors[field] = rule.message || 'Invalid value';
            }
        });

        return errors;
    }
}

// Event: Close alert on click
document.addEventListener('click', (e) => {
    if (e.target.classList.contains('close')) {
        e.target.parentElement.remove();
    }
});

// Page load animations
document.addEventListener('DOMContentLoaded', () => {
    // Add fade-in animation to cards
    const cards = document.querySelectorAll('.stat-card, .section, .upload-card, .analysis-card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.animation = `fadeIn 0.5s ease ${index * 0.1}s forwards`;
    });
});

// Add CSS animations
const style = document.createElement('style');
style.textContent = `
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
`;
document.head.appendChild(style);

console.log('CDR Analysis System initialized');
