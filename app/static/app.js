const promptInput = document.getElementById("prompt");
const sendBtn = document.getElementById("sendBtn");
const responseEl = document.getElementById("response");
const healthStatus = document.getElementById("healthStatus");

async function fetchHealth() {
  try {
    const res = await fetch("/api/health");
    if (!res.ok) throw new Error("health check failed");
    const data = await res.json();
    healthStatus.textContent = data.status === "ok" ? "online" : "unbekannt";
    healthStatus.classList.add("text-emerald-300");
  } catch (error) {
    healthStatus.textContent = "offline";
    healthStatus.classList.add("text-rose-300");
  }
}

async function sendMessage() {
  const message = promptInput.value.trim();
  if (!message) {
    responseEl.textContent = "Bitte gib eine Frage ein, damit ich antworten kann.";
    return;
  }

  sendBtn.disabled = true;
  sendBtn.textContent = "Generiere Antwort...";
  responseEl.textContent = "AI denkt nach...";

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    if (!res.ok) throw new Error("api error");
    const data = await res.json();
    responseEl.textContent = data.reply;
  } catch (error) {
    responseEl.textContent =
      "Ups, da ist etwas schiefgelaufen. Bitte prüfe die API oder versuche es erneut.";
  } finally {
    sendBtn.disabled = false;
    sendBtn.textContent = "Antwort generieren";
  }
}

sendBtn.addEventListener("click", sendMessage);
fetchHealth();
