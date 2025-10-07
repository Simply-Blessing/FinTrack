// app.js - FinTrack v2 frontend
function qs(sel){return document.querySelector(sel)}
function qsa(sel){return document.querySelectorAll(sel)}

function showToast(msg){
  const t = qs("#toast");
  t.querySelector(".msg").textContent = msg || "Done!";
  t.classList.remove("hidden");
  setTimeout(()=>t.classList.add("hidden"),1500);
}

async function loadList(){
  const res = await fetch("/api/list");
  const data = await res.json();
  const container = qs("#expensesList");
  container.innerHTML = "";
  if(!data.expenses || data.expenses.length===0){
    container.innerHTML = "<p>No expenses yet.</p>";
    return;
  }
  data.expenses.forEach(e=>{
    const div = document.createElement("div"); div.className="exp-row";
    const left = document.createElement("div"); left.className="exp-left";
    const desc = document.createElement("div"); desc.className="exp-desc"; desc.textContent = e.description;
    const date = document.createElement("div"); date.className="exp-date"; date.textContent = e.date;
    left.appendChild(desc); left.appendChild(date);
    const right = document.createElement("div"); right.className="exp-amt"; right.textContent = `${e.currency} ${Number(e.amount).toFixed(2)}`;
    div.appendChild(left); div.appendChild(right);
    container.appendChild(div);
  });
}

async function addExpense(){
  const desc = qs("#add-desc").value;
  const amount = parseFloat(qs("#add-amount").value);
  const currency = qs("#add-currency").value;
  const res = await fetch("/api/add", {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({description:desc, amount: amount, currency: currency})});
  const data = await res.json();
  if(data.error){ alert(data.error); return; }
  showToast("Expense added!");
  qs("#add-desc").value=""; qs("#add-amount").value="";
  await loadList();
}

async function updateExpense(){
  const id = parseInt(qs("#upd-id").value);
  const desc = qs("#upd-desc").value || undefined;
  const amount = qs("#upd-amount").value ? parseFloat(qs("#upd-amount").value) : undefined;
  const currency = qs("#upd-currency").value || undefined;
  const res = await fetch(`/api/update/${id}`, {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({description:desc, amount: amount, currency: currency})});
  const data = await res.json();
  if(data.error){ alert(data.error); return; }
  showToast("Expense updated!");
  await loadList();
}

async function deleteExpense(){
  const id = parseInt(qs("#del-id").value);
  const res = await fetch(`/api/delete/${id}`, {method:"DELETE"});
  const data = await res.json();
  if(data.error){ alert(data.error); return; }
  showToast("Deleted!");
  qs("#del-id").value="";
  await loadList();
}

async function getSummary(){
  const month = qs("#sum-month").value;
  const year = qs("#sum-year").value;
  const params = new URLSearchParams();
  if(month) params.set("month", month);
  if(year) params.set("year", year);
  const res = await fetch("/api/summary?"+params.toString());
  const data = await res.json();
  const out = qs("#summaryResult");
  if(data.error){ out.textContent = data.error; return; }
  out.textContent = (data.summary||[]).join("\\n");
}

async function filterExpenses(){
  const desc = qs("#f-desc").value;
  const month = qs("#f-month").value;
  const year = qs("#f-year").value;
  const amount = qs("#f-amount").value;
  const params = new URLSearchParams();
  if(desc) params.set("description", desc);
  if(month) params.set("month", month);
  if(year) params.set("year", year);
  if(amount) params.set("amount", amount);
  const res = await fetch("/api/filter?"+params.toString());
  const data = await res.json();
  const c = qs("#filterResult");
  c.innerHTML = "";
  if(!data.expenses || data.expenses.length===0){ c.innerHTML = "<p>No results.</p>"; return; }
  data.expenses.forEach(e=>{
    const p = document.createElement("div"); p.className="exp-row";
    p.innerHTML = `<div class="exp-left"><div class="exp-desc">${e.description}</div><div class="exp-date">${e.date}</div></div><div class="exp-amt">${e.currency} ${Number(e.amount).toFixed(2)}</div>`;
    c.appendChild(p);
  });
}

async function setBudget(){
  const month = parseInt(qs("#b-month").value);
  const amount = parseFloat(qs("#b-amount").value);
  const currency = qs("#b-currency").value;
  const res = await fetch("/api/budget", {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify({month: month, amount: amount, currency: currency})});
  const data = await res.json();
  if(data.error){ alert(data.error); return; }
  showToast("Budget set!");
}

async function exportCSV(){
  const res = await fetch("/api/export");
  const data = await res.json();
  if(data.error){ qs("#exportResult").textContent = data.error; return; }
  qs("#exportResult").textContent = "Export finished (files saved on server if pandas installed).";
}

// Tab handling
function activateTab(name){
  qsa(".tab").forEach(t=> t.classList.toggle("active", t.dataset.tab===name));
  qsa(".panel").forEach(p=> p.classList.toggle("hidden", p.id !== "panel-"+name));
  if(name==="list") loadList();
}

document.addEventListener("DOMContentLoaded", ()=>{
  qsa(".tab").forEach(t=> t.addEventListener("click", ()=> activateTab(t.dataset.tab)));
  qs("#addBtn").addEventListener("click", addExpense);
  qs("#updBtn").addEventListener("click", updateExpense);
  qs("#delBtn").addEventListener("click", deleteExpense);
  qs("#refreshList").addEventListener("click", loadList);
  qs("#sumBtn").addEventListener("click", getSummary);
  qs("#fBtn").addEventListener("click", filterExpenses);
  qs("#bBtn").addEventListener("click", setBudget);
  qs("#expBtn").addEventListener("click", exportCSV);
  loadList();
});
