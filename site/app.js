"use strict";
const $ = id => document.getElementById(id);
const percent = number => (number * 100).toFixed(1) + "%";
const metricKeys = ["cv_f1","accuracy","precision","recall","f1","roc_auc"];
const allowedIds = ["baseline","logistic","knn","svm"];
function validate(data) {
  if (data.scope !== "synthetic-education-only" || data.samples !== 600 ||
      data.train !== 480 || data.test !== 120 || data.features !== 6 || data.folds !== 5 ||
      !Array.isArray(data.models) || data.models.length !== 4 ||
      !allowedIds.includes(data.selected_by_training_cv)) throw Error("Invalid aggregate metadata");
  if (data.models.map(m => m.id).join(",") !== allowedIds.join(",")) throw Error("Invalid models");
  for (const model of data.models) {
    if (typeof model.name !== "string" ||
        metricKeys.some(key => !Number.isFinite(model[key]) || model[key] < 0 || model[key] > 1) ||
        !Array.isArray(model.confusion) || model.confusion.length !== 2 ||
        model.confusion.some(row => !Array.isArray(row) || row.length !== 2 ||
          row.some(n => !Number.isInteger(n) || n < 0)) ||
        model.confusion.flat().reduce((a,b) => a+b,0) !== data.test) throw Error("Invalid aggregate model");
  }
  return data;
}
function cell(tag, value) {
  const e = document.createElement(tag); e.textContent = value; return e;
}
function render(data) {
  for (const key of ["samples","features","train","test"]) $(key).textContent = data[key];
  const selected = data.models.find(m => m.id === data.selected_by_training_cv);
  $("selection").textContent = "Selected by training-only CV F1: " + selected.name + ".";
  const buttons = [];
  function inspect(model) {
    for (const button of buttons) button.setAttribute("aria-pressed", String(button.dataset.id === model.id));
    $("matrix-caption").textContent = model.name + " — synthetic confusion matrix";
    for (let r=0;r<2;r++) for(let c=0;c<2;c++) $("m"+r+c).textContent = model.confusion[r][c];
    $("model-status").textContent = model.name + ": held-out F1 " + percent(model.f1) + ".";
  }
  for (const model of data.models) {
    const tr = document.createElement("tr");
    const th = cell("th",model.name); th.scope="row"; tr.append(th);
    for (const key of metricKeys) tr.append(cell("td",percent(model[key])));
    $("results").append(tr);
    const button=cell("button",model.name); button.type="button"; button.dataset.id=model.id;
    button.setAttribute("aria-pressed","false"); button.addEventListener("click",()=>inspect(model));
    buttons.push(button); $("models").append(button);
  }
  for (const [name,count] of Object.entries(data.missing_counts)) {
    const row=document.createElement("div"); row.className="missing-row";
    row.append(cell("span",name));
    const meter=document.createElement("meter"); meter.min=0; meter.max=data.train; meter.value=count;
    meter.setAttribute("aria-label",name+" missing entries: "+count+" of "+data.train);
    row.append(meter,cell("span",count)); $("missing").append(row);
  }
  $("versions").textContent = "Seed "+data.seed+" · NumPy "+data.versions.numpy+" · scikit-learn "+data.versions.scikit_learn;
  inspect(selected);
  $("build-status").textContent="Synthetic aggregate results loaded.";
}
async function load() {
  try {
    const get = async path => {
      const res=await fetch(path,{redirect:"error",cache:"no-store"});
      if(!res.ok) throw Error("Aggregate file unavailable");
      return res.json();
    };
    const [metrics,build]=await Promise.all([get("metrics.json"),get("build-info.json")]);
    if(build.scope!=="synthetic-education-only" || !/^[a-f0-9]{40}$/.test(build.commit)) throw Error("Invalid build metadata");
    render(validate(metrics));
    $("commit").textContent="Source commit: "+build.commit;
  } catch {
    $("build-status").textContent="Synthetic evaluation unavailable. No results are displayed.";
  }
}
load();
