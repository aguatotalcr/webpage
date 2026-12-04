
const f=document.getElementById('cform');
if(f){f.addEventListener('submit',async e=>{
 const key=f.dataset.key, ok=document.getElementById('ok');
 const d=Object.fromEntries(new FormData(f));
 const msg=`Hola, soy ${d.nombre}. Servicio: ${d.servicio}. Zona: ${d.zona}. ${d.mensaje} (Tel: ${d.telefono})`;
 if(!key){e.preventDefault();
   location.href='https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(msg);return;}
 e.preventDefault();
 try{const r=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json'},
  body:JSON.stringify({access_key:key,subject:'Nueva solicitud web: '+d.servicio,...d})});
  if((await r.json()).success){f.reset();ok.style.display='block';ok.textContent='¡Gracias! Le contactaremos muy pronto.';}
  else throw 0;}catch(_){location.href='https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(msg);}
});}
