const sendButton = document.getElementById("send-btn");
const messageInput = document.getElementById("message");
const chatBox = document.getElementById("chat-box");
const modelSelect = document.getElementById("model");

async function sendMessage() {
    const message = messageInput.value.trim();

    if (message === "") {
        return;
    }

    const userMessage = document.createElement("div");
    userMessage.className = "message";
    userMessage.innerText = "You: " + message;
    chatBox.appendChild(userMessage);

    messageInput.value = "";
    sendButton.disabled = true;

    const loadingMessage = document.createElement("div");
    loadingMessage.className = "message";
    loadingMessage.innerText = "Bot is typing...";
    chatBox.appendChild(loadingMessage);

    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message,
                model: modelSelect.value
            })
        });

        const data = await response.json();

        loadingMessage.remove();

        const botMessage = document.createElement("div");
        botMessage.className = "message";

        if (!response.ok) {
            botMessage.innerText =
                "Error: " + (data.error || "Something went wrong.");
        } else {
            botMessage.innerText = "Bot: " + data.response;
        }

        chatBox.appendChild(botMessage);

    } catch (error) {
        loadingMessage.remove();

        const errorMessage = document.createElement("div");
        errorMessage.className = "message";
        errorMessage.innerText =
            "Error:Could not connect to the server.";

        chatBox.appendChild(errorMessage);
        console.error(error);

    } finally {
        sendButton.disabled = false;
        messageInput.focus();
        chatBox.scrollTop = chatBox.scrollHeight;
    }
}

sendButton.addEventListener("click", sendMessage);

messageInput.addEventListener("keydown", function (event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});