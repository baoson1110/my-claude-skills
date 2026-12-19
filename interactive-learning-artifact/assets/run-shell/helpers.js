// ---------- tiện ích ----------
const NS='http://www.w3.org/2000/svg';
function el(tag,attrs,parent){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(parent)parent.appendChild(e);return e}
function css(v){return getComputedStyle(document.documentElement).getPropertyValue(v).trim()}
function rng(seed){let s=seed>>>0;return()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296}}
function normal(r){let u=0,v=0;while(u===0)u=r();while(v===0)v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)}
const fmt=(x,d=2)=>x.toFixed(d);  // decimal point (lessons 2026-10)
function frame(svg,o){svg.innerHTML='';const W=+svg.viewBox.baseVal.width,H=+svg.viewBox.baseVal.height;
  const L=o.padL||48,R=W-(o.padR||14),T=o.padT||14,B=H-(o.padB||30);
  const x=v=>L+(v-o.x0)/(o.x1-o.x0)*(R-L), y=v=>B-(v-o.y0)/(o.y1-o.y0)*(B-T);
  el('line',{x1:L,y1:B,x2:R,y2:B,stroke:css('--line')},svg);el('line',{x1:L,y1:T,x2:L,y2:B,stroke:css('--line')},svg);
  (o.xt||[]).forEach(t=>{const tx=el('text',{x:x(t[0]),y:B+16,'text-anchor':'middle'},svg);tx.textContent=t[1]});
  (o.yt||[]).forEach(t=>{const ty=el('text',{x:L-6,y:y(t[0])+4,'text-anchor':'end'},svg);ty.textContent=t[1]});
  if(o.xl){const t=el('text',{x:(L+R)/2,y:H-2,'text-anchor':'middle'},svg);t.textContent=o.xl}
  if(o.yl){const t=el('text',{x:L+4,y:T+4,'text-anchor':'start'},svg);t.textContent=o.yl}
  return {x,y,L,R,T,B}}
function path(pts){return pts.map((p,i)=>(i?'L':'M')+p[0].toFixed(1)+','+p[1].toFixed(1)).join('')}
function label(svg,x,y,txt,color,anchor){const t=el('text',{x,y,'text-anchor':anchor||'start'},svg);t.textContent=txt;if(color)t.style.fill=color;return t}


// predict(id, onPick): wires a .predict block; clicking only marks the option and writes a neutral line.
function predict(id,onPick){const box=document.getElementById(id);if(!box)return;const fb=box.querySelector('.fb');
  box.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{box.querySelectorAll('button').forEach(x=>x.classList.remove('chosen'));b.classList.add('chosen');fb.textContent=onPick?onPick(b.dataset.v):'Đã ghi nhận. Đọc tiếp để kiểm tra.'}))}
