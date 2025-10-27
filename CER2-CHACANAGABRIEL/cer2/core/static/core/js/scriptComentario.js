const KEY = "comentarios_panel_v1";

const form     = document.getElementById("form-comentario");
const textarea = document.getElementById("texto");
const btnPub   = document.getElementById("publicar");
const btnLimp  = document.getElementById("limpiar");
const msg      = document.getElementById("msg");
const lista    = document.getElementById("lista-comentarios");

let comentarios = cargar();

aparicion();

textarea.addEventListener("input", () => {
  const hayTexto = textarea.value.trim().length > 0;
  btnPub.disabled = !hayTexto;
  if(hayTexto) msg.classList.add("d-none");
});

form.addEventListener("submit", (e) => {
  e.preventDefault();
  const texto = textarea.value.trim();
  if(!texto){
    msg.classList.remove("d-none");
    return;
  }

  const ahora = new Date();
  const comentario = {
    id: ahora.getTime(),
    texto,
    iso: ahora.toISOString()
  };

  comentarios.push(comentario);
  guardar(comentarios);
  textarea.value = "";
  btnPub.disabled = true;
  aparicion();
});

btnLimp.addEventListener("click", () => {
  textarea.value = "";
  btnPub.disabled = true;
  msg.classList.add("d-none");
  textarea.focus();
});

textarea.addEventListener("keydown", (e) => {
  if((e.ctrlKey || e.metaKey) && e.key === "Enter" && !btnPub.disabled){
    form.requestSubmit();
  }
});

document.getElementById("btn-volver")
  ?.addEventListener("click", ()=> history.back());

function cargar(){
  try{
    const raw = localStorage.getItem(KEY);
    return raw ? JSON.parse(raw) : [];
  }catch{
    return [];
  }
}
function guardar(data){
  localStorage.setItem(KEY, JSON.stringify(data));
}
function formatearFecha(iso){
  try{
    return new Intl.DateTimeFormat("es-CL", { dateStyle:"short", timeStyle:"short" })
           .format(new Date(iso));
  }catch{
    const d = new Date(iso);
    const pad = n => String(n).padStart(2,"0");
    return `${pad(d.getDate())}/${pad(d.getMonth()+1)}/${d.getFullYear()} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
  }
}
function aparicion(){
  const items = [...comentarios].sort((a,b)=> b.id - a.id);
  lista.innerHTML = items.length ? "" : `<div class="text-muted">Aun no hay Comentarios</div>`;
  for(const c of items) lista.appendChild(ccomentario(c));
}
function ccomentario(c){
  const card = document.createElement("article");
  card.className = "comentario card p-3";

  const meta = document.createElement("div");
  meta.className = "small text-muted mb-2";
  meta.textContent = `Comentario Publicado: ${formatearFecha(c.iso)}`;

  const texto = document.createElement("div");
  texto.className = "comentario-texto";
  texto.textContent = c.texto;

  card.append(meta, texto);
  return card;
}