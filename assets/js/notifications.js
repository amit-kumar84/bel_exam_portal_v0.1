/**
 * Enhanced Notification System
 * Handles auto-dismiss and user interactions for flash messages and alerts
 */

document.addEventListener('DOMContentLoaded', function() {
  initializeFlashMessages();
});

function initializeFlashMessages() {
  const flashMessages = document.querySelectorAll('.flash-message[data-auto-dismiss]');
  
  flashMessages.forEach((message) => {
    const dismissTime = parseInt(message.getAttribute('data-auto-dismiss')) || 5000;
    
    // Add close button event listener
    const closeBtn = message.querySelector('.close-btn');
    if (closeBtn) {
      closeBtn.addEventListener('click', function(e) {
        e.preventDefault();
        dismissFlashMessage(message);
      });
    }
    
    // Auto-dismiss after specified time
    setTimeout(() => {
      if (message && message.parentElement) {
        dismissFlashMessage(message);
      }
    }, dismissTime);
  });

  // Initialize regular alert boxes (static alerts with validation errors, etc.)
  initializeAlerts();
}

function dismissFlashMessage(message) {
  if (!message) return;
  
  message.classList.add('fade-out');
  
  // Remove from DOM after animation completes
  setTimeout(() => {
    if (message.parentElement) {
      message.parentElement.remove();
    }
  }, 400); // Match animation duration
}

function initializeAlerts() {
  const alerts = document.querySelectorAll('.alert:not(.flash-message)');
  
  alerts.forEach((alert) => {
    // Add icon if not present
    const icon = alert.querySelector('.icon');
    if (!icon && !alert.querySelector('i')) {
      const iconSpan = document.createElement('div');
      iconSpan.className = 'icon';
      
      // Determine icon based on alert type
      if (alert.classList.contains('alert-danger')) {
        iconSpan.innerHTML = '<i class="fas fa-exclamation-circle"></i>';
      } else if (alert.classList.contains('alert-success')) {
        iconSpan.innerHTML = '<i class="fas fa-check-circle"></i>';
      } else if (alert.classList.contains('alert-warning')) {
        iconSpan.innerHTML = '<i class="fas fa-exclamation-triangle"></i>';
      } else if (alert.classList.contains('alert-info')) {
        iconSpan.innerHTML = '<i class="fas fa-info-circle"></i>';
      }
      
      if (alert.firstChild) {
        alert.insertBefore(iconSpan, alert.firstChild);
      } else {
        alert.appendChild(iconSpan);
      }
    }
  });
}

/**
 * Create and display a toast notification programmatically
 * @param {string} message - The message to display
 * @param {string} type - Type: 'success', 'error', 'warning', 'info'
 * @param {number} duration - Duration in ms (default: 5000)
 */
function showToast(message, type = 'info', duration = 5000) {
  const alertClass = type === 'error' ? 'alert-danger' : `alert-${type}`;
  
  const icons = {
    'success': '<i class="fas fa-check-circle"></i>',
    'error': '<i class="fas fa-exclamation-circle"></i>',
    'danger': '<i class="fas fa-exclamation-circle"></i>',
    'warning': '<i class="fas fa-exclamation-triangle"></i>',
    'info': '<i class="fas fa-info-circle"></i>',
  };
  
  const iconHtml = icons[type] || icons['info'];
  
  const toastHTML = `
    <div class="flash-message ${alertClass} fade show" role="alert" data-auto-dismiss="${duration}">
      <div class="icon">${iconHtml}</div>
      <div class="content">${message}</div>
      <button type="button" class="close-btn" aria-label="Close"><i class="fas fa-times"></i></button>
    </div>
  `;
  
  const container = document.querySelector('.container');
  if (container && container.parentElement) {
    const toastWrapper = document.createElement('div');
    toastWrapper.className = 'container mt-3';
    toastWrapper.innerHTML = toastHTML;
    container.parentElement.insertBefore(toastWrapper, container.nextSibling);
    
    const toastElement = toastWrapper.querySelector('.flash-message');
    const closeBtn = toastElement.querySelector('.close-btn');
    
    if (closeBtn) {
      closeBtn.addEventListener('click', function(e) {
        e.preventDefault();
        dismissFlashMessage(toastElement);
      });
    }
    
    // Auto-dismiss
    setTimeout(() => {
      if (toastElement && toastElement.parentElement) {
        dismissFlashMessage(toastElement);
      }
    }, duration);
  }
}

// Export for use in other scripts
window.Notifications = {
  showToast: showToast,
  dismiss: dismissFlashMessage
};
