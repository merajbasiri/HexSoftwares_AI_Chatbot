async function sendMessage() {
    const inputField = document.getElementById('user-input');
    const message = inputField.value.trim();

    if (message === "") return;

    // نمایش پیام کاربر
    appendMessage(message, 'user-message');
    inputField.value = '';
    scrollToBottom();

    // نمایش انیمیشن تایپ کردن
    const loadingId = appendLoading();
    scrollToBottom();

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();
        
        // حذف لودینگ
        const loadingElement = document.getElementById(loadingId);
        if (loadingElement) loadingElement.remove();

        if (data.response) {
            appendMessage(data.response, 'bot-message');
        } else {
            appendMessage("Sorry, I encountered an error.", 'bot-message');
        }

    } catch (error) {
        const loadingElement = document.getElementById(loadingId);
        if (loadingElement) loadingElement.remove();
        appendMessage("Network Error. Please try again.", 'bot-message');
    }
    
    scrollToBottom();
}

function appendMessage(text, className) {
    const chatBox = document.getElementById('chat-box');
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${className}`;
    
    // استفاده از فرمت‌کننده دستی به جای کتابخانه خارجی marked
    msgDiv.innerHTML = formatMessage(text); 
    
    chatBox.appendChild(msgDiv);
}

// تابع اختصاصی برای فرمت‌دهی متن (بدون نیاز به کتابخانه خارجی)
function formatMessage(text) {
    if (!text) return "";
    return text
        // تبدیل **متن** به بولد
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        // تبدیل *متن* به ایتالیک
        .replace(/\*(.*?)\*/g, '<em>$1</em>')
        // تبدیل خط جدید به <br>
        .replace(/\n/g, '<br>')
        // تبدیل لیست‌های خط تیره به دایره توپر
        .replace(/- (.*?)(<br>|$)/g, '• $1$2');
}

function appendLoading() {
    const chatBox = document.getElementById('chat-box');
    const loadingDiv = document.createElement('div');
    const id = 'loading-' + Date.now();
    loadingDiv.id = id;
    loadingDiv.className = 'message bot-message';
    loadingDiv.innerHTML = '<div class="typing-indicator"><span></span><span></span><span></span></div>';
    chatBox.appendChild(loadingDiv);
    return id;
}

function scrollToBottom() {
    const chatBox = document.getElementById('chat-box');
    chatBox.scrollTop = chatBox.scrollHeight;
}

function handleEnter(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}