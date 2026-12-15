const historyPanel = document.querySelector("section");
const empty = document.querySelector("#empty");
const composer = document.querySelector(".composer");
const input = composer.querySelector("textarea");
const statusLine = document.querySelector("#status");
const endpoint = "/api/messages";

async function request(method, path, message) {
  const options = { method };
  if (message !== undefined) {
    options.headers = { "Content-Type": "application/json" };
    options.body = JSON.stringify({ message });
  }
  const response = await fetch(path, options);
  if (response.status === 204) return;
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || "请求失败，请刷新后重试");
  return data;
}

// 串行处理操作，避免连点发送或重复删除。
let busy = false;
async function perform(action) {
  if (busy) return;
  busy = true;
  statusLine.textContent = "处理中…";
  const controls = document.querySelectorAll("button, textarea");
  controls.forEach(control => control.disabled = true);
  try {
    const result = await action();
    statusLine.textContent = result;
    if (!historyPanel.querySelector("article")) {
      empty.textContent = "还没有聊天记录，发一条消息试试吧。";
      empty.hidden = false;
    }
  } catch (error) {
    statusLine.textContent = error instanceof TypeError
      ? "连接失败，请检查 Flask 是否正在运行。" : error.message;
  } finally {
    controls.forEach(control => control.disabled = false);
    busy = false;
  }
}

function appendRecord(record) {
  const article = document.querySelector("#record").content.firstElementChild.cloneNode(true);
  const question = article.querySelector(".question");
  const editor = article.querySelector(".editor");
  const field = editor.querySelector("textarea");
  const actions = article.querySelector("footer");
  const confirmation = article.querySelector(".confirmation");
  const path = endpoint + "/" + record.id;
  question.textContent = record.message;
  article.querySelector(".reply").textContent = record.reply;

  function setMode(mode) {
    question.hidden = mode === "edit";
    editor.hidden = mode !== "edit";
    confirmation.hidden = mode !== "delete";
    actions.hidden = mode !== "read";
  }

  article.querySelector(".edit").onclick = () => {
    field.value = question.textContent;
    setMode("edit");
    field.focus();
  };
  article.querySelector(".delete").onclick = () => setMode("delete");
  article.querySelectorAll(".cancel").forEach(button => {
    button.onclick = () => setMode("read");
  });
  editor.onsubmit = event => {
    event.preventDefault();
    perform(async () => {
      const updated = await request("PATCH", path, field.value);
      question.textContent = updated.message;
      setMode("read");
      return "已保存修改";
    });
  };
  article.querySelector(".remove").onclick = () => perform(async () => {
    await request("DELETE", path);
    article.remove();
    return "已删除记录";
  });
  empty.hidden = true;
  historyPanel.append(article);
}

composer.onsubmit = async event => {
  event.preventDefault();
  await perform(async () => {
    const record = await request("POST", endpoint, input.value);
    appendRecord(record);
    input.value = "";
    historyPanel.scrollTop = historyPanel.scrollHeight;
    return "已发送";
  });
  input.focus();
};

perform(async () => {
  empty.hidden = true;
  const records = await request("GET", endpoint);
  records.forEach(appendRecord);
  historyPanel.scrollTop = historyPanel.scrollHeight;
  return "";
});
