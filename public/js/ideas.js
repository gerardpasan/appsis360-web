// Formulario de propuestas: validación y envío a /api/ideas
(function(){
  var f=document.getElementById('ideaForm'),m=document.getElementById('fMsg'),b=document.getElementById('fBtn');
  document.getElementById('fT').value=Date.now();
  var q=new URLSearchParams(location.search),a=q.get('app');
  if(a){var s=document.getElementById('fApp');for(var i=0;i<s.options.length;i++)if(s.options[i].value===a)s.value=a;}
  if(q.get('enviado')){f.innerHTML='<div class="ok"><h2>¡Gracias!</h2><p>Hemos recibido tu propuesta. La leeremos y la tendremos en cuenta para las próximas versiones.</p></div>';}
  if(q.get('error')){m.textContent='No se ha podido enviar. Revisa los campos e inténtalo de nuevo.';m.className='fmsg err';}
  f.addEventListener('submit',function(ev){
    ev.preventDefault();
    if(!f.mensaje.value.trim()||f.mensaje.value.trim().length<10){m.textContent='Escribe tu propuesta (al menos 10 caracteres).';m.className='fmsg err';f.mensaje.focus();return;}
    if(f.email.value&&!f.email.checkValidity()){m.textContent='Revisa el email o déjalo vacío.';m.className='fmsg err';f.email.focus();return;}
    if(!f.acepto.checked){m.textContent='Marca la casilla de la política de privacidad.';m.className='fmsg err';return;}
    b.disabled=true;b.textContent='Enviando…';m.textContent='';m.className='fmsg';
    fetch('/api/ideas',{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)})
      .then(function(r){return r.json().then(function(j){if(!r.ok||!j.ok)throw new Error(j.error||'');});})
      .then(function(){f.innerHTML='<div class="ok"><h2>¡Gracias!</h2><p>Hemos recibido tu propuesta. La leeremos y la tendremos en cuenta para las próximas versiones.</p></div>';window.scrollTo(0,0);})
      .catch(function(e){b.disabled=false;b.textContent='Enviar propuesta';m.textContent=e.message||'No se ha podido enviar. Inténtalo de nuevo en un rato.';m.className='fmsg err';});
  });
})();
