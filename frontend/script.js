// Replace with the ApiUrl output printed after `sam deploy`
const API_URL = "https://YOUR_API_ID.execute-api.YOUR_REGION.amazonaws.com/contact";

const form = document.getElementById("contact-form");
const statusEl = document.getElementById("status");
const btn = document.getElementById("submit-btn");

function setStatus(text, type) {
  statusEl.textContent = text;
  statusEl.className = type || "";
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const payload = {
    name: form.name.value.trim(),
    email: form.email.value.trim(),
    message: form.message.value.trim(),
  };

  if (!payload.name || !payload.email || !payload.message) {
    setStatus("Please fill in all fields.", "err");
    return;
  }

  btn.disabled = true;
  setStatus("Sending...");

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    if (res.ok) {
      setStatus(data.message, "ok");
      form.reset();
    } else {
      setStatus(data.error || "Something went wrong.", "err");
    }
  } catch (err) {
    setStatus("Network error. Please try again.", "err");
  } finally {
    btn.disabled = false;
  }
});
