// lista de frases de Palabra secreta: [pack, idioma, texto que se busca, texto que se dice]
const fs=require('fs'); global.window={}; require('/home/claude/palabras/words.js'); require('/home/claude/palabras/words-en.js');
const LN={A:'a',B:'be',C:'ce',D:'de',E:'e',F:'efe',G:'ge',H:'hache',I:'i',J:'jota',K:'ka',L:'ele',M:'eme',N:'ene','Ñ':'eñe',O:'o',P:'pe',Q:'cu',R:'erre',S:'ese',T:'te',U:'u',V:'ve',W:'doble ve',X:'equis',Y:'ye',Z:'zeta'};
const out=[]; const cap=s=>s.charAt(0).toUpperCase()+s.slice(1);
for(const k in LN){ out.push(['letras','es',LN[k],'La '+LN[k]+'.']); if(k!=='Ñ') out.push(['letras','en',k,'The letter '+k+'.']); }
const F=[['¡Muy bien!','Very good!'],['¡Bravo!','Bravo!'],['¡Genial!','Great!'],['¡Increíble!','Amazing!'],['¡Bien ahí!','Nice one!'],['Era','It was'],['¡Empate!',"It's a tie!"],['¡Elegí una letra!','Pick a letter!'],['¡Al barro!','Into the mud!'],['¿Quién juega?',"Who's playing?"],['¡La adivinaste de una!','You guessed it in one go!']];
F.forEach(([a,b])=>{ out.push(['letras','es',a,a==='Era'?'Era...':a]); out.push(['letras','en',b,b==='It was'?'It was...':b]); });
let i=0; for(const c in window.PS_WORDS){ i++; window.PS_WORDS[c].split('|').map(s=>s.trim()).filter(Boolean).forEach(s=>{ const w=s.slice(0,s.lastIndexOf(' ')).trim(); out.push(['c'+i,'es',w.toLowerCase(),cap(w.toLowerCase())+'.']); const e=window.PS_WORDS_EN[w]; if(e) out.push(['c'+i,'en',e.toLowerCase(),cap(e.toLowerCase())+'.']); }); }
const seen={}, L=out.filter(x=>{const k=x[1]+'|'+x[2]; if(seen[k]) return false; return seen[k]=1;}).map((x,n)=>({k:'p'+n,p:x[0],l:x[1],t:x[2],d:x[3]}));
fs.writeFileSync('palabras.json',JSON.stringify(L)); console.log(L.length);
