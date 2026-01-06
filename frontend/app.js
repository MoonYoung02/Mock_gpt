const input = document.getElementById("user-input");
const button = document.getElementById("send-button");
const chatBox = document.getElementById("chat-box");

button.addEventListener("click", async () => {
  const message = input.value.trim();
  if (message === "") return;

  // 내 메시지 표시
  const myMsg = document.createElement("p");
  myMsg.textContent = "🧑‍💻 나: " + message;
  chatBox.appendChild(myMsg);

  // 서버에 POST 요청 보내기
  const res = await fetch("http://localhost:8000/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: message }),
  });

  const data = await res.json();

  // GPT 응답 표시
  const gptMsg = document.createElement("p");
  gptMsg.textContent = "🤖 GPT: " + data.reply;
  chatBox.appendChild(gptMsg);

  input.value = "";
});
