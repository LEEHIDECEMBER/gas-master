# artifact 버전(index.html)을 로그인 없는 설치형 웹앱(PWA)으로 바꾸는 스크립트
# 사용: python3 convert_local.py 원본.html 결과.html
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()

def R(a, b):
    global s
    assert a in s, ("NOTFOUND", a[:70])
    s = s.replace(a, b, 1)

VER = '12.17-2'

R('<meta name="claude:search"', '''<meta name="theme-color" content="#ffd000">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="가스기능장">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" href="icon-192.png">
<meta name="claude:search"''')

R('</style>\n</head>', '''#toast{position:fixed;left:50%;bottom:90px;transform:translateX(-50%);background:var(--ink);color:#fff;padding:10px 16px;border-radius:20px;font-size:14px;z-index:90;opacity:0;pointer-events:none;transition:opacity .2s;max-width:calc(100vw - 32px)}
#toast.on{opacity:1}
header{padding-top:max(clamp(18px,3vw,36px),env(safe-area-inset-top))}
</style>
</head>''')

R('<p id="sync">진도는 이 브라우저에 저장됩니다.</p>', '<p id="sync">진도·오답노트·메모는 이 기기에만 저장돼요. 기기를 바꾸거나 앱을 지우기 전에 진도 탭에서 백업 파일을 저장해 두세요.</p>\n <p>버전 ' + VER + '</p>')
R('<button id="memoBtn"', '<div id="toast" role="status"></div>\n<button id="memoBtn"')

R("let P=null,view='study',ex=null,drill=null,timer=null,db=null;", "let P=null,view='study',ex=null,drill=null,timer=null;")
R('''const loadLocal=()=>{try{return JSON.parse(localStorage.getItem('gq2'))}catch(e){return null}};
let saveT=null;
function save(){
 P.upd=Date.now();
 try{localStorage.setItem('gq2',JSON.stringify(P))}catch(e){}
 if(db){clearTimeout(saveT);saveT=setTimeout(()=>{db.doc('progress/main').set(JSON.parse(JSON.stringify(P))).catch(()=>{})},1200)}
}''', '''// ── 저장: 이 기기 localStorage만 (같은 주소의 다른 앱과 공간을 같이 쓰므로 키 앞에 gm.)
const lsGet=k=>{try{return JSON.parse(localStorage.getItem('gm.'+k)||'null')}catch(e){return null}};
const lsSet=(k,v)=>{try{localStorage.setItem('gm.'+k,JSON.stringify(v));return true}catch(e){return false}};
const loadLocal=()=>lsGet('p');
function save(){P.upd=Date.now();if(!lsSet('p',P))toast('기기 저장 공간이 부족해요. 메모 일부를 지워 주세요.')}
const toast=t=>{const e=document.getElementById('toast');e.textContent=t;e.classList.add('on');clearTimeout(e._t);e._t=setTimeout(()=>e.classList.remove('on'),2400)};''')

# 진도 탭에 백업
R(''' <h3>처음부터 다시</h3>''', ''' <h3>백업</h3><p class="small">이 앱의 기록은 이 기기에만 있어요. 앱(홈 화면 아이콘)을 지우거나 기기를 바꾸면 사라지니, 가끔 백업 파일을 저장해 두세요. 다른 기기에서는 ‘백업 불러오기’로 이어서 할 수 있어요.</p>
 <div class="row"><button class="btn pri" id="bkSave">백업 파일 저장</button><button class="btn" id="bkLoad">백업 불러오기</button><input type="file" id="bkFile" accept=".json,application/json" hidden></div>
 <p class="small" id="bkMsg"></p>
 <h3>처음부터 다시</h3>''')
R(''' const rb=document.getElementById('reset');''', ''' document.getElementById('bkSave').onclick=backupSave;
 document.getElementById('bkLoad').onclick=()=>document.getElementById('bkFile').click();
 document.getElementById('bkFile').onchange=e=>{const f=e.target.files[0];if(f)backupLoad(f);e.target.value=''};
 const rb=document.getElementById('reset');''')

R("window.gqMemoKey=", r"""// ── 백업: 진도와 메모(gm. 키 전부)를 JSON 파일 하나로
async function backupSave(){
 const data={app:'gas-master',v:1,at:new Date().toISOString(),keys:{}};
 for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k&&k.startsWith('gm.'))data.keys[k]=localStorage.getItem(k)}
 const name=`gas-master-backup-${today()}.json`,blob=new Blob([JSON.stringify(data)],{type:'application/json'});
 const msg=document.getElementById('bkMsg');
 try{const file=new File([blob],name,{type:'application/json'});
  if(navigator.canShare&&navigator.canShare({files:[file]})){await navigator.share({files:[file],title:name});msg.textContent='백업 파일을 보냈어요. 파일 앱이나 메일에 저장해 두세요.';return}}catch(e){if(e&&e.name==='AbortError')return}
 const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1000);
 msg.textContent='백업 파일('+name+')을 저장했어요.'}
function backupLoad(f){const msg=document.getElementById('bkMsg');const rd=new FileReader();
 rd.onload=()=>{let d;try{d=JSON.parse(rd.result)}catch(e){msg.textContent='백업 파일을 읽지 못했어요.';return}
  if(!d||d.app!=='gas-master'||!d.keys||!d.keys['gm.p']){msg.textContent='이 앱의 백업 파일이 아니에요.';return}
  const b=document.getElementById('bkLoad');
  if(b.dataset.c!=='1'){b.dataset.c='1';b._f=f;b.textContent='지금 기록을 백업으로 바꿀까요? 한 번 더 누르면 바꿉니다';
   b.onclick=()=>backupLoad(b._f);msg.textContent=`${(d.at||'').slice(0,10)}에 만든 백업이에요.`;return}
  for(const k of Object.keys(localStorage))if(k.startsWith('gm.'))localStorage.removeItem(k);
  try{for(const k in d.keys)if(k.startsWith('gm.'))localStorage.setItem(k,d.keys[k])}catch(e){msg.textContent='저장 공간이 부족해 일부만 불러왔어요.'}
  P=Object.assign(blank(),loadLocal()||{});ex=null;drill=null;clearInterval(timer);toast('백업을 불러왔어요');render()};
 rd.readAsText(f)}
window.gqMemoKey=""")

a = s.index(' // 기기 간 저장\n')
b = s.index('})();\n}\n</script>', a)
s = s[:a] + s[b:]

R("const load=k=>{try{return JSON.parse(localStorage.getItem('gqmemo:'+k))}catch(e){return null}};\nfunction save(){try{localStorage.setItem('gqmemo:'+key,JSON.stringify(M))}catch(e){$('mPage').textContent='저장 공간이 부족합니다'}}",
  "const load=k=>{try{return JSON.parse(localStorage.getItem('gm.memo.'+k))}catch(e){return null}};\nfunction save(){M.upd=Date.now();try{localStorage.setItem('gm.memo.'+key,JSON.stringify(M))}catch(e){$('mPage').textContent='저장 공간이 부족해요. 쪽을 지워 주세요'}}")
R('// 메모장: 할당량마다 따로 저장되는 손글씨(기본) + 타이핑 메모. 이 기기 브라우저에 저장.', '// 메모장: 할당량마다 따로 저장되는 손글씨(기본) + 타이핑 메모. 이 기기에만 저장(gm.memo.할당량).')

# 서비스 워커 등록(오프라인·설치)
R('</script>\n</body>', "</script>\n<script>if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>\n</body>")

s = s.replace('오답노트와 진도표, 손글씨와 타이핑이 되는 팝업 메모장이 있고', '오답노트와 진도표, 손글씨와 타이핑이 되는 팝업 메모장, 백업 파일이 있고')
open(dst, 'w', encoding='utf-8').write(s)
print('ok')
