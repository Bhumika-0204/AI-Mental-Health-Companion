const sendBtn = document.getElementById("sendBtn");
const userInput = document.getElementById("userInput");
const responseArea = document.getElementById("responseArea");

sendBtn.addEventListener("click", async () => {
  const userText = userInput.value.trim();
  if (!userText) return;

  responseArea.innerHTML = "Thinking... 💭";

  const response = await fetch("http://127.0.0.1:5000/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: userText }),
  });

  const data = await response.text();
  responseArea.innerHTML = data;
});
