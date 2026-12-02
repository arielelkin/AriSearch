const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const F=vm.runInNewContext(fs.readFileSync("atlas/fibonacci.js","utf8")+";FibonacciVoronoi");
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1];
const near=(x,y)=>Math.abs(x-y)<1e-8;
const key=p=>p.map(x=>Math.round(x*1e8)).join(",");
const edges=new Map();
const types=new Map();
for(let n=-110;n<=110;n++)for(let m=-3;m<=3;m++){
 const t=F.tile(n,m),v=t.vertices.map(([x,y])=>[x+t.x,y+t.y]);
 const area=Math.abs(v.reduce((a,[x,y],i)=>{const [u,w]=v[(i+1)%6];return a+x*w-y*u},0))/2;
 if(types.has(t.kind))assert(near(area,types.get(t.kind)));else types.set(t.kind,area);
 for(let i=0;i<6;i++) {
   let a=v[i],b=v[(i+1)%6],k=[key(a),key(b)].sort().join(";");
   if(!edges.has(k))edges.set(k,[]); edges.get(k).push([n,m]);
   for(let j=n-2;j<=n+2;j++)for(let l=m-1;l<=m+1;l++){
     const other=F.tile(j,l);
     assert((a[0]-t.x)**2+(a[1]-t.y)**2 < (a[0]-other.x)**2+(a[1]-other.y)**2+1e-9);
   }
 }
}
for(const ids of edges.values()){
 if(!ids.some(([n,m])=>Math.abs(n)<110&&Math.abs(m)<3))continue;
 assert.equal(ids.length,2);
 for(let N=2;N<=32;N++)assert.notEqual(F.colorId(...ids[0],N),F.colorId(...ids[1],N));
}
for(let N=2;N<=32;N++)assert.equal(new Set(Array.from({length:100},(_,i)=>F.colorId(i-50,0,N))).size,Math.max(N,3));
for(let n of [-1000001,-29,-1,0,123,1000001])for(let m of [-13,-2,0,3]){
 const t=F.tile(n,m),u=F.tile(n,m+2);assert.equal(u.x,t.x);assert.equal(u.y-t.y,4);assert.deepEqual(u.vertices,t.vertices);
}
console.log("Passed",types.size,"distinct shape areas; 1,547 polygons; pairings, nearest-site inequalities, period and palette sizes 2–32.");
