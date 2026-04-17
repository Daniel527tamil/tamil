const aiChatBox = document.getElementById('aiChatBox');
const chatInput = document.getElementById('chatInput');

function appendChat(role, text) {

    const div = document.createElement('div');

    div.className =
        role === 'user'
        ? 'text-end'
        : 'text-start';

    div.innerHTML = `
        <div class="p-2 m-2 rounded bg-light border">
            ${text}
        </div>
    `;

    aiChatBox.appendChild(div);

    aiChatBox.scrollTop =
        aiChatBox.scrollHeight;
}

async function askAI() {

    const msg = chatInput.value.trim();

    if (!msg) return;

    appendChat('user', msg);

    chatInput.value = '';

    const res = await fetch('/chat', {

        method: 'POST',

        headers: {
            'Content-Type': 'application/json'
        },

        body: JSON.stringify({
            message: msg
        })

    });

    const data = await res.json();

    appendChat('bot', data.reply);
}

chatInput.addEventListener('keypress', e => {

    if (e.key === 'Enter')
        askAI();

});