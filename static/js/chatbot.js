// Sena Mitra - AI Defence Preparation Chatbot

document.addEventListener('DOMContentLoaded', function () {
  const triggerBtn = document.getElementById('chatbotTriggerBtn');
  const drawer = document.getElementById('chatbotDrawer');
  const closeBtn = document.getElementById('chatbotCloseBtn');
  const chatBody = document.getElementById('chatBody');
  const chatInput = document.getElementById('chatInput');
  const sendBtn = document.getElementById('chatSendBtn');
  const suggestionsBox = document.getElementById('chatSuggestions');

  if (!triggerBtn || !drawer) return;

  // Toggle drawer
  triggerBtn.addEventListener('click', function () {
    drawer.classList.toggle('open');
    if (drawer.classList.contains('open')) {
      chatInput.focus();
    }
  });

  if (closeBtn) {
    closeBtn.addEventListener('click', function () {
      drawer.classList.remove('open');
    });
  }

  // Parse basic Markdown (bold, lists, code) into HTML
  function parseMarkdown(text) {
    let html = text
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/`([^`]+)`/g, '<code class="text-warning">$1</code>');

    // Convert bullet points
    html = html.replace(/^[ \t]*[-*][ \t]+(.*)$/gm, '<li>$1</li>');
    html = html.replace(/(<li>[\s\S]*?<\/li>)/g, '<ul class="mb-2 ps-3">$1</ul>');

    // Convert numbered lists
    html = html.replace(/^[ \t]*(\d+)\.[ \t]+(.*)$/gm, '<li>$2</li>');
    html = html.replace(/(<li>[\s\S]*?<\/li>)/g, '<ol class="mb-2 ps-3">$1</ol>');

    // Paragraph breaks
    html = html.replace(/\n\n+/g, '<br><br>');
    return html;
  }

  // Append message to chat body
  function appendMessage(sender, text) {
    const bubble = document.createElement('div');
    bubble.className = `chat-bubble ${sender}`;
    if (sender === 'bot') {
      bubble.innerHTML = parseMarkdown(text);
    } else {
      bubble.textContent = text;
    }
    chatBody.appendChild(bubble);
    chatBody.scrollTop = chatBody.scrollHeight;
  }

  // Send message to server
  function sendMessage(text) {
    const query = text || chatInput.value.trim();
    if (!query) return;

    appendMessage('user', query);
    chatInput.value = '';

    // Typing indicator
    const typingIndicator = document.createElement('div');
    typingIndicator.className = 'chat-bubble bot typing';
    typingIndicator.innerHTML = '<span class="spinner-grow spinner-grow-sm text-warning me-1"></span> Sena Mitra is strategizing...';
    chatBody.appendChild(typingIndicator);
    chatBody.scrollTop = chatBody.scrollHeight;

    fetch('/chatbot/api/ask', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: query })
    })
    .then(res => res.json())
    .then(data => {
      typingIndicator.remove();
      appendMessage('bot', data.reply);

      // Update suggestion pills if provided
      if (data.suggestions && data.suggestions.length > 0 && suggestionsBox) {
        let pillsHtml = '';
        data.suggestions.forEach(s => {
          pillsHtml += `<span class="suggestion-pill" data-query="${s}">${s}</span>`;
        });
        suggestionsBox.innerHTML = pillsHtml;
      }
    })
    .catch(err => {
      typingIndicator.remove();
      appendMessage('bot', 'Communication line jammed. Please retry sending your query.');
    });
  }

  if (sendBtn) {
    sendBtn.addEventListener('click', function () {
      sendMessage();
    });
  }

  if (chatInput) {
    chatInput.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') {
        e.preventDefault();
        sendMessage();
      }
    });
  }

  // Click on suggestion pills
  if (suggestionsBox) {
    suggestionsBox.addEventListener('click', function (e) {
      if (e.target.classList.contains('suggestion-pill')) {
        const query = e.target.getAttribute('data-query');
        sendMessage(query);
      }
    });
  }
});
