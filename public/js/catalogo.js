// Filtro del catálogo de apps
document.querySelectorAll('.chip').forEach(b=>b.addEventListener('click',()=>{
  document.querySelectorAll('.chip').forEach(x=>x.setAttribute('aria-pressed',x===b));
  const f=b.dataset.f;
  document.querySelectorAll('#catalogo .card').forEach(c=>c.hidden=!(f==='*'||c.dataset.cat===f));
}));
