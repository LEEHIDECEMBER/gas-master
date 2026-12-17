// 문제·이론을 합쳐 out/data.json 생성
const T={...require("./src/TA.js"),...require("./src/TB.js"),...require("./src/TC.js")};
const LV={A:[["A6","A5"],["A4","A8"],["A9","A2"],["A7","A3"],["A1","A10"]],B:[["B4","B5"],["B8","B7"],["B1","B3"],["B6","B2"],["B9","B10"]],C:[["C2","C5"],["C3","C6"],["C4","C8"],["C1","C7"],["C9","C10"]]};
const units=[],qs=[];
for(const s of "ABC"){
  const m=require("./src/"+s+".js");
  for(const u of m.units){
    const lv=5-LV[s].findIndex(p=>p.includes(u.id));
    if(lv>5||!T[u.id])throw new Error("unit "+u.id);
    units.push({id:u.id,s,t:u.t,lv,sec:T[u.id]});
  }
  const cnt={};
  for(const [u,q,o,e] of m.q){cnt[u]=(cnt[u]||0)+1;qs.push({id:u+"-"+cnt[u],u,q,o,e,m:/\d/.test(o[0])?1:0})}
}
// 시드 고정 셔플
let seed=20261217;const rnd=()=>(seed=(seed*1103515245+12345)%2147483648)/2147483648;
const sh=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
// 해금 순서: 중요도 높은 것부터, 같은 중요도 안에서는 세 과목을 번갈아
const order=[];
for(let lv=5;lv>=1;lv--){
  const per={};for(const s of "ABC")per[s]=sh(qs.filter(q=>q.u[0]===s&&units.find(u=>u.id===q.u).lv===lv).map(q=>q.id));
  while(Object.values(per).some(a=>a.length))for(const s of "ABC")if(per[s].length)order.push(per[s].shift());
}
const out={v:1,units,q:qs,order};
require("fs").writeFileSync(__dirname+"/../data.json",JSON.stringify(out));
console.log("units",units.length,"q",qs.length,"memorize",qs.filter(q=>q.m).length,"bytes",JSON.stringify(out).length);
